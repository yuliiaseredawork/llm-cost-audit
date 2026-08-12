from __future__ import annotations

import argparse
import json
import random
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import anthropic

import db
import features
import retrieval


BASE_DIR = Path(__file__).resolve().parent

# The task caps parallelism at 4 threads.
MAX_WORKERS = 4

# Retry policy for throttling and overload: up to 5 attempts total,
# with an exponentially growing pause plus jitter.
MAX_ATTEMPTS = 5
BASE_DELAY_SECONDS = 1.0
RETRY_STATUS_CODES = (429, 529)

# Rough ratio used only to warn about an oversized digest payload.
CHARS_PER_TOKEN = 3.5
DIGEST_WARN_TOKENS = 150_000

_print_lock = threading.Lock()


def log(message: str) -> None:
    with _print_lock:
        print(message, flush=True)


def with_retry(label: str, function, *args, **kwargs):
    """Call function, retrying 429 and 529 with an exponential backoff."""
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            return function(*args, **kwargs)
        except anthropic.APIStatusError as error:
            retryable = error.status_code in RETRY_STATUS_CODES
            if not retryable or attempt == MAX_ATTEMPTS:
                raise
            delay = BASE_DELAY_SECONDS * (2 ** (attempt - 1)) + random.uniform(0, 0.5)
            log(
                f"    ! {label}: HTTP {error.status_code}, "
                f"attempt {attempt}/{MAX_ATTEMPTS}, waiting {delay:.1f}s"
            )
            time.sleep(delay)

    raise RuntimeError("retry loop exhausted without returning")


def process_ticket(ticket: dict, run_id: str) -> dict:
    """Run all four per-ticket features. Four API calls, always in this order."""
    text = ticket["text"]
    ticket_id = ticket["id"]

    toxic = with_retry(f"{ticket_id} moderate", features.moderate, text, run_id)
    category = with_retry(f"{ticket_id} classify", features.classify, text, run_id)
    heading = with_retry(f"{ticket_id} title", features.title, text, run_id)
    reply = with_retry(f"{ticket_id} answer", features.answer, text, [], run_id)

    return {
        "id": ticket_id,
        "text": text,
        "expected_tier": ticket["expected_tier"],
        "toxic": toxic,
        "category": category,
        "title": heading,
        "answer": reply,
    }


def load_traffic(path: Path, limit: int | None) -> list[dict]:
    if not path.is_file():
        raise SystemExit(f"Traffic file not found: {path}")

    tickets = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(tickets, list) or not tickets:
        raise SystemExit(f"Traffic file must contain a non-empty list: {path}")

    for position, ticket in enumerate(tickets):
        missing = {"id", "text", "expected_tier"} - set(ticket)
        if missing:
            raise SystemExit(f"Ticket at position {position} is missing fields: {sorted(missing)}")

    return tickets[:limit] if limit else tickets


def run_stats(run_id: str, after_id: int) -> dict:
    """Read the cost of this run back out of costs.db, the only source of truth."""
    connection = db.connect()
    try:
        totals = connection.execute(
            """
            SELECT COUNT(*) AS calls,
                   COALESCE(SUM(input_tokens), 0)  AS input_tokens,
                   COALESCE(SUM(cache_write), 0)   AS cache_write,
                   COALESCE(SUM(cache_read), 0)    AS cache_read,
                   COALESCE(SUM(output_tokens), 0) AS output_tokens,
                   COALESCE(SUM(cost_usd), 0.0)    AS cost_usd
            FROM llm_calls WHERE run_id = ? AND id > ?
            """,
            (run_id, after_id),
        ).fetchone()

        per_feature = connection.execute(
            """
            SELECT feature,
                   COUNT(*) AS calls,
                   SUM(input_tokens + cache_write + cache_read) AS input_tokens,
                   SUM(output_tokens) AS output_tokens,
                   SUM(cost_usd) AS cost_usd
            FROM llm_calls WHERE run_id = ? AND id > ?
            GROUP BY feature ORDER BY SUM(cost_usd) DESC
            """,
            (run_id, after_id),
        ).fetchall()
    finally:
        connection.close()

    return {"totals": dict(totals), "per_feature": [dict(row) for row in per_feature]}


def print_summary(run_id: str, after_id: int, processed: int, failed: list, elapsed: float) -> None:
    stats = run_stats(run_id, after_id)
    totals = stats["totals"]
    all_tokens = (
        totals["input_tokens"]
        + totals["cache_write"]
        + totals["cache_read"]
        + totals["output_tokens"]
    )

    print()
    print("=" * 72)
    print(f"RUN SUMMARY   run_id={run_id}")
    print("=" * 72)
    print(f"  tickets processed : {processed}   failed: {len(failed)}")
    print(f"  wall time         : {elapsed:.1f}s")
    print()
    print(f"  API calls         : {totals['calls']:,}")
    print(f"  input tokens      : {totals['input_tokens']:,}")
    print(f"  cache write       : {totals['cache_write']:,}")
    print(f"  cache read        : {totals['cache_read']:,}")
    print(f"  output tokens     : {totals['output_tokens']:,}")
    print(f"  TOTAL tokens      : {all_tokens:,}")
    print(f"  TOTAL cost        : ${totals['cost_usd']:.4f}")

    if stats["per_feature"]:
        print()
        print(f"  {'feature':10} {'calls':>7} {'in tokens':>12} {'out tokens':>11} {'cost':>10}")
        print(f"  {'-' * 10} {'-' * 7} {'-' * 12} {'-' * 11} {'-' * 10}")
        for row in stats["per_feature"]:
            print(
                f"  {row['feature']:10} {row['calls']:>7,} {row['input_tokens']:>12,} "
                f"{row['output_tokens']:>11,} {row['cost_usd']:>9.4f}$"
            )

    if failed:
        print()
        print(f"  FAILURES ({len(failed)}):")
        for ticket_id, error in failed[:10]:
            print(f"    {ticket_id}: {error}")
        if len(failed) > 10:
            print(f"    ... and {len(failed) - 10} more")
    print("=" * 72)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Replay support traffic through all features and record the cost."
    )
    parser.add_argument("--run", required=True, help="Run id, for example: before")
    parser.add_argument("--file", required=True, help="Traffic JSON file")
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Process only the first N tickets. Use it for a cheap smoke test.",
    )
    args = parser.parse_args()

    run_id = args.run
    tickets = load_traffic(Path(args.file), args.limit)

    db.init_db()

    # Rows are filtered by id, so re-using a run id never mixes two runs together.
    connection = db.connect()
    try:
        after_id = connection.execute("SELECT COALESCE(MAX(id), 0) FROM llm_calls").fetchone()[0]
        already = connection.execute(
            "SELECT COUNT(*) FROM llm_calls WHERE run_id = ?", (run_id,)
        ).fetchone()[0]
    finally:
        connection.close()

    if already:
        log(f"! run_id {run_id!r} already has {already} rows in costs.db.")
        log("  The summary below covers only this run; older rows stay untouched.")

    print(f"tickets   : {len(tickets)}")
    print(f"model     : {features.MODEL}")
    print(f"API calls : {len(tickets) * 4} + 1 digest = {len(tickets) * 4 + 1}")
    print(f"workers   : {MAX_WORKERS}")
    print()

    # Build the retrieval index once, in the main thread. Its cache is a shared
    # global with a single temp file, so letting 4 threads race to build it
    # would duplicate the work and could corrupt the cache.
    log("warming up the retrieval index ...")
    retrieval.retrieve("warm up", k=1)

    started = time.perf_counter()
    results: list[dict] = []
    failed: list[tuple[str, str]] = []
    done = 0

    try:
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            futures = {
                pool.submit(process_ticket, ticket, run_id): ticket for ticket in tickets
            }
            for future in as_completed(futures):
                ticket = futures[future]
                done += 1
                try:
                    result = future.result()
                except Exception as error:  # one bad ticket must not kill the run
                    failed.append((ticket["id"], f"{type(error).__name__}: {error}"))
                    log(f"[{done:4}/{len(tickets)}] {ticket['id']}  FAILED  {type(error).__name__}: {error}")
                    continue

                results.append(result)
                flag = " TOXIC" if result["toxic"] else ""
                log(
                    f"[{done:4}/{len(tickets)}] {result['id']}  "
                    f"{result['expected_tier']:8} -> {result['category']:32}{flag}"
                )
    except KeyboardInterrupt:
        log("\ninterrupted, printing the summary for what already completed")
        print_summary(run_id, after_id, len(results), failed, time.perf_counter() - started)
        sys.exit(130)

    # One digest per run, over every ticket that made it through.
    if results:
        conversations = [
            {
                "id": item["id"],
                "request": item["text"],
                "category": item["category"],
                "title": item["title"],
                "answer": item["answer"],
            }
            for item in sorted(results, key=lambda item: item["id"])
        ]
        payload_chars = len(json.dumps(conversations, ensure_ascii=False, indent=2))
        estimate = int(payload_chars / CHARS_PER_TOKEN)
        log(f"\ndigest over {len(conversations)} conversations (~{estimate:,} input tokens)")
        if estimate > DIGEST_WARN_TOKENS:
            log("  ! this payload is close to the context window and may be rejected")

        try:
            with_retry("digest", features.digest, conversations, run_id)
            log("digest done")
        except Exception as error:
            failed.append(("digest", f"{type(error).__name__}: {error}"))
            log(f"digest FAILED: {type(error).__name__}: {error}")

    print_summary(run_id, after_id, len(results), failed, time.perf_counter() - started)


if __name__ == "__main__":
    main()
