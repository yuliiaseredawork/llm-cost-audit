from __future__ import annotations

import argparse
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import db
import features
import llm
import retrieval
from replay import MAX_WORKERS, log, with_retry


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_GOLDEN = BASE_DIR / "golden.json"

JUDGE_MODEL = "claude-sonnet-5"
JUDGE_MAX_TOKENS = 300

JUDGE_PROMPT = """You are grading one answer produced by a customer support assistant.

QUESTION:
{question}

REQUIRED FACTS. The answer passes only if EVERY item below is present:
{requirements}

ANSWER UNDER TEST:
{answer}

Grading rules:
- Wording may differ, but every number, deadline, limit and section name must match in meaning.
- A missing, wrong or contradicted number is a failure.
- If a required item says the answer must admit the information is unavailable, then the
  answer has to actually say it does not have that information. Inventing a plausible
  fact instead is a failure.
- If a required item says the answer must offer escalation to a human, then the answer
  has to actually point the user to human support.
- Extra correct information is fine and is never a reason to fail.

Reply with one JSON object and nothing else. No markdown fence, no commentary:
{{"pass": true, "reason": "one short sentence"}}
"""


def response_text(response: Any) -> str:
    return "".join(getattr(block, "text", "") for block in response.content).strip()


def parse_verdict(raw: str) -> tuple[bool, str]:
    """Pull {"pass": bool, "reason": str} out of the judge reply."""
    text = raw.strip()
    if text.startswith("```"):
        text = re.sub(r"^```[a-zA-Z]*\s*", "", text)
        text = re.sub(r"\s*```$", "", text)

    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end <= start:
        raise ValueError(f"no JSON object in the judge reply: {raw[:200]!r}")

    payload = json.loads(text[start : end + 1])
    if not isinstance(payload.get("pass"), bool):
        raise ValueError(f"the judge did not return a boolean 'pass': {payload!r}")
    return payload["pass"], str(payload.get("reason", "")).strip()


def judge(item: dict, answer: str, run_id: str) -> tuple[bool, str]:
    requirements = "\n".join(
        f"{number}. {fact}" for number, fact in enumerate(item["must_have"], start=1)
    )
    prompt = JUDGE_PROMPT.format(
        question=item["question"], requirements=requirements, answer=answer
    )
    response = llm.call(
        feature="judge",
        model=JUDGE_MODEL,
        run_id=run_id,
        max_tokens=JUDGE_MAX_TOKENS,
        messages=[{"role": "user", "content": prompt}],
    )
    return parse_verdict(response_text(response))


def evaluate(item: dict, run_id: str) -> dict:
    result = {
        "id": item["id"],
        "tier": item["tier"],
        "question": item["question"],
        "must_have": item["must_have"],
        "source": item.get("source"),
        "passed": False,
        "reason": "",
    }

    answer = with_retry(f"{item['id']} answer", features.answer, item["question"], [], run_id)
    result["answer"] = answer

    passed, reason = with_retry(f"{item['id']} judge", judge, item, answer, run_id)
    result["passed"] = passed
    result["reason"] = reason
    return result


def load_golden(path: Path, limit: int | None) -> list[dict]:
    if not path.is_file():
        raise SystemExit(f"Golden file not found: {path}")

    items = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(items, list) or not items:
        raise SystemExit(f"Golden file must contain a non-empty list: {path}")

    for position, item in enumerate(items):
        missing = {"id", "tier", "question", "must_have"} - set(item)
        if missing:
            raise SystemExit(f"Item at position {position} is missing fields: {sorted(missing)}")
        if not item["must_have"]:
            raise SystemExit(f"Item {item['id']} has an empty must_have list")

    return items[:limit] if limit else items


def run_cost(run_id: str, after_id: int) -> tuple[int, float]:
    connection = db.connect()
    try:
        row = connection.execute(
            "SELECT COUNT(*), COALESCE(SUM(cost_usd), 0.0) FROM llm_calls "
            "WHERE run_id = ? AND id > ?",
            (run_id, after_id),
        ).fetchone()
    finally:
        connection.close()
    return int(row[0]), float(row[1])


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Grade answer() against golden.json using an LLM judge."
    )
    parser.add_argument("--file", type=Path, default=DEFAULT_GOLDEN, help="Golden set JSON")
    parser.add_argument("--run", default="eval", help="Run id written to costs.db. Default: eval")
    parser.add_argument("--limit", type=int, default=None, help="Grade only the first N items")
    parser.add_argument(
        "--show-answers", action="store_true", help="Print the full answer for every failure"
    )
    args = parser.parse_args()

    items = load_golden(args.file, args.limit)
    run_id = args.run

    db.init_db()
    connection = db.connect()
    try:
        after_id = connection.execute("SELECT COALESCE(MAX(id), 0) FROM llm_calls").fetchone()[0]
    finally:
        connection.close()

    print(f"questions : {len(items)}")
    print(f"answer    : {features.MODEL}")
    print(f"judge     : {JUDGE_MODEL}")
    print(f"API calls : {len(items)} answers + {len(items)} judgements = {len(items) * 2}")
    print()

    # Same reason as in replay.py: build the shared index once, before the pool.
    log("warming up the retrieval index ...")
    retrieval.retrieve("warm up", k=1)

    started = time.perf_counter()
    results: list[dict] = []
    errors: list[tuple[str, str]] = []
    done = 0

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        futures = {pool.submit(evaluate, item, run_id): item for item in items}
        for future in as_completed(futures):
            item = futures[future]
            done += 1
            try:
                result = future.result()
            except Exception as error:
                errors.append((item["id"], f"{type(error).__name__}: {error}"))
                log(f"[{done:3}/{len(items)}] {item['id']}  ERROR  {type(error).__name__}: {error}")
                continue

            results.append(result)
            mark = "PASS" if result["passed"] else "FAIL"
            tail = "" if result["passed"] else f"  {result['reason']}"
            log(f"[{done:3}/{len(items)}] {result['id']}  {result['tier']:8}  {mark}{tail}")

    results.sort(key=lambda item: item["id"])
    passed = sum(1 for item in results if item["passed"])
    failures = [item for item in results if not item["passed"]]

    print()
    print("=" * 72)
    print(f"SCORE: {passed}/{len(items)}")
    print("=" * 72)

    # Denominators come from the input, never from the results, so a question
    # that errored out still counts against its tier instead of vanishing.
    graded = {item["id"]: item for item in results}

    print()
    print("by tier:")
    for tier in ("trivial", "standard", "hard"):
        group = [item for item in items if item["tier"] == tier]
        if group:
            hits = sum(1 for item in group if graded.get(item["id"], {}).get("passed"))
            print(f"  {tier:9} {hits:3}/{len(group)}")

    # The hard questions with no source are the hallucination guard.
    unanswerable = [item for item in items if item.get("source") is None]
    if unanswerable:
        hits = sum(1 for item in unanswerable if graded.get(item["id"], {}).get("passed"))
        print(f"  {'(no answer in kb)':9} {hits:3}/{len(unanswerable)}"
              f"   <- admitted the gap instead of inventing a fact")

    if failures:
        print()
        print(f"FAILURES ({len(failures)}):")
        for item in failures:
            source = item["source"] or "not in the knowledge base"
            print()
            print(f"  {item['id']}  {item['tier']}   source: {source}")
            print(f"    question : {item['question']}")
            print(f"    required : {' | '.join(item['must_have'])}")
            print(f"    verdict  : {item['reason']}")
            if args.show_answers:
                print(f"    answer   : {item['answer'][:600]}")

    if errors:
        print()
        print(f"ERRORS ({len(errors)}) - these never reached the judge:")
        for item_id, message in errors:
            print(f"  {item_id}: {message}")

    calls, cost = run_cost(run_id, after_id)
    print()
    print(f"{calls} API calls, ${cost:.4f}, {time.perf_counter() - started:.1f}s")


if __name__ == "__main__":
    main()
