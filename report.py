from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

import db


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_TRAFFIC = BASE_DIR / "traffic_500.json"
DAYS_PER_MONTH = 30

# Chart geometry: 1080x1350 px at dpi 200.
CHART_DPI = 200
CHART_SIZE_INCHES = (1080 / CHART_DPI, 1350 / CHART_DPI)

# "Input tokens" everywhere in this report means the whole inbound prompt:
# fresh tokens plus cache writes plus cache reads. Counting only the fresh
# ones would make a cached run look like it shrank the prompt.
INPUT_TOKENS_SQL = "input_tokens + cache_write + cache_read"


def available_runs() -> list[tuple[str, int]]:
    connection = db.connect()
    try:
        return [
            (row[0], row[1])
            for row in connection.execute(
                "SELECT run_id, COUNT(*) FROM llm_calls GROUP BY run_id ORDER BY MIN(id)"
            )
        ]
    finally:
        connection.close()


def require_run(run_id: str) -> None:
    runs = dict(available_runs())
    if run_id in runs:
        return
    print(f"No rows in costs.db for run_id {run_id!r}.", file=sys.stderr)
    if runs:
        print("Available runs:", file=sys.stderr)
        for name, calls in runs.items():
            print(f"  {name}  ({calls} calls)", file=sys.stderr)
    else:
        print("The table is empty. Run replay.py first.", file=sys.stderr)
    raise SystemExit(1)


def feature_rows(run_id: str) -> list[dict]:
    connection = db.connect()
    try:
        rows = connection.execute(
            f"""
            SELECT feature,
                   COUNT(*)                      AS calls,
                   SUM(cost_usd)                 AS total_usd,
                   AVG({INPUT_TOKENS_SQL})       AS avg_input_tokens,
                   AVG(latency_ms)               AS avg_latency_ms
            FROM llm_calls
            WHERE run_id = ?
            GROUP BY feature
            ORDER BY SUM(cost_usd) DESC
            """,
            (run_id,),
        ).fetchall()
    finally:
        connection.close()
    return [dict(row) for row in rows]


def run_totals(run_id: str) -> dict:
    connection = db.connect()
    try:
        row = connection.execute(
            f"""
            SELECT COUNT(*)                       AS calls,
                   COALESCE(SUM(cost_usd), 0.0)   AS cost_usd,
                   COALESCE(SUM({INPUT_TOKENS_SQL}), 0) AS input_tokens,
                   COALESCE(SUM(output_tokens), 0)      AS output_tokens,
                   COALESCE(SUM(escalated), 0)          AS escalated
            FROM llm_calls WHERE run_id = ?
            """,
            (run_id,),
        ).fetchone()
        latencies = [
            item[0]
            for item in connection.execute(
                "SELECT latency_ms FROM llm_calls WHERE run_id = ?", (run_id,)
            )
        ]
    finally:
        connection.close()

    totals = dict(row)
    totals["median_latency_ms"] = statistics.median(latencies) if latencies else 0.0
    totals["avg_latency_ms"] = statistics.mean(latencies) if latencies else 0.0
    totals["avg_input_tokens"] = (
        totals["input_tokens"] / totals["calls"] if totals["calls"] else 0.0
    )
    totals["escalated_share"] = (
        totals["escalated"] / totals["calls"] if totals["calls"] else 0.0
    )
    return totals


def traffic_size(path: Path, run_id: str) -> tuple[int, str]:
    """Number of requests the run replayed, and where that number came from."""
    if path.is_file():
        try:
            tickets = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(tickets, list) and tickets:
                return len(tickets), path.name
        except (json.JSONDecodeError, OSError):
            pass

    # Fallback: one answer call was made per request.
    connection = db.connect()
    try:
        count = connection.execute(
            "SELECT COUNT(*) FROM llm_calls WHERE run_id = ? AND feature = 'answer'",
            (run_id,),
        ).fetchone()[0]
    finally:
        connection.close()
    return count, "costs.db (answer calls)"


def monthly_cost(run_cost: float, requests_in_file: int, requests_per_day: int) -> float:
    if requests_in_file <= 0:
        return 0.0
    return (run_cost / requests_in_file) * requests_per_day * DAYS_PER_MONTH


# --------------------------------------------------------------------------
# Fixed-width table rendering. No third-party formatting libraries.
# --------------------------------------------------------------------------

COLUMNS = (
    ("feature", 10, "<"),
    ("calls", 7, ">"),
    ("total_usd", 12, ">"),
    ("pct_of_total", 13, ">"),
    ("avg_input_tokens", 18, ">"),
    ("avg_latency_ms", 16, ">"),
)


def render_row(values: list[str]) -> str:
    return "  ".join(
        f"{value:{align}{width}}" for value, (_, width, align) in zip(values, COLUMNS)
    )


def print_run_report(run_id: str, requests_per_day: int, traffic_path: Path) -> None:
    require_run(run_id)
    rows = feature_rows(run_id)
    totals = run_totals(run_id)
    grand_total = totals["cost_usd"]

    header = render_row([name for name, _, _ in COLUMNS])
    rule = "  ".join("-" * width for _, width, _ in COLUMNS)

    print()
    print(f"RUN: {run_id}")
    print()
    print(header)
    print(rule)
    for row in rows:
        share = (row["total_usd"] / grand_total * 100) if grand_total else 0.0
        print(
            render_row(
                [
                    row["feature"],
                    f"{row['calls']:,}",
                    f"{row['total_usd']:.4f}",
                    f"{share:.1f}%",
                    f"{row['avg_input_tokens']:,.0f}",
                    f"{row['avg_latency_ms']:,.0f}",
                ]
            )
        )
    print(rule)
    # The TOTAL row keeps the same meaning as the column headers: both
    # token and latency figures stay per-call averages, never sums.
    print(
        render_row(
            [
                "TOTAL",
                f"{totals['calls']:,}",
                f"{grand_total:.4f}",
                "100.0%",
                f"{totals['avg_input_tokens']:,.0f}",
                f"{totals['avg_latency_ms']:,.0f}",
            ]
        )
    )
    print()
    print(
        f"  input tokens counted as fresh + cache_write + cache_read"
        f"   |   summed input tokens: {totals['input_tokens']:,}"
        f"   |   median latency: {totals['median_latency_ms']:,.0f} ms"
    )

    requests_in_file, source = traffic_size(traffic_path, run_id)
    print()
    print(f"MONTHLY EXTRAPOLATION   ({requests_per_day:,} requests/day, {DAYS_PER_MONTH} days)")
    print(f"  requests in file: {requests_in_file:,}   source: {source}")
    print()

    if requests_in_file <= 0:
        print("  Cannot extrapolate: the number of requests in the run is unknown.")
        return

    per_request = grand_total / requests_in_file
    monthly = monthly_cost(grand_total, requests_in_file, requests_per_day)

    print("  monthly = (run_cost / requests_in_file) * requests_per_day * 30")
    print(f"          = (${grand_total:.4f} / {requests_in_file:,}) * {requests_per_day:,} * {DAYS_PER_MONTH}")
    print(f"          = ${per_request:.6f} * {requests_per_day:,} * {DAYS_PER_MONTH}")
    print(f"          = ${monthly:,.2f}")
    print()
    print(f"  cost per request : ${per_request:.6f}")
    print(f"  cost per day     : ${per_request * requests_per_day:,.2f}")
    print(f"  cost per month   : ${monthly:,.2f}")
    print(f"  cost per year    : ${monthly * 12:,.2f}")


# --------------------------------------------------------------------------
# Chart
# --------------------------------------------------------------------------


def print_chart(run_id: str, out_path: Path, xmax: float | None) -> None:
    require_run(run_id)
    rows = feature_rows(run_id)
    if not rows:
        raise SystemExit(f"Nothing to chart for run {run_id!r}.")

    import matplotlib

    matplotlib.use("Agg")  # file output only, no interactive window
    import matplotlib.pyplot as plt

    # barh draws the first item at the bottom, so reverse to get the
    # most expensive feature on top.
    ordered = list(reversed(rows))
    labels = [row["feature"] for row in ordered]
    values = [row["total_usd"] for row in ordered]
    total = sum(row["total_usd"] for row in rows)
    highest = max(values)

    figure, axes = plt.subplots(figsize=CHART_SIZE_INCHES, dpi=CHART_DPI)
    colors = ["#c44536" if value == highest else "#4a6fa5" for value in values]
    bars = axes.barh(labels, values, color=colors, height=0.62)

    limit = xmax if xmax is not None else highest * 1.18
    axes.set_xlim(0, limit)

    for bar, value in zip(bars, values):
        share = (value / total * 100) if total else 0.0
        # Keep the label inside the axes when the bar is nearly full width.
        inside = value > limit * 0.75
        axes.text(
            value - limit * 0.015 if inside else value + limit * 0.015,
            bar.get_y() + bar.get_height() / 2,
            f"${value:,.2f}  ({share:.1f}%)",
            va="center",
            ha="right" if inside else "left",
            fontsize=9,
            color="white" if inside else "#222222",
            fontweight="bold",
        )

    axes.set_xlabel("cost, USD", fontsize=10)
    axes.set_title(
        f"LLM cost by feature\nrun: {run_id}    total: ${total:,.2f}",
        fontsize=13,
        fontweight="bold",
        pad=16,
    )
    axes.tick_params(axis="y", labelsize=11)
    axes.tick_params(axis="x", labelsize=9)
    axes.grid(axis="x", linestyle=":", alpha=0.4)
    axes.set_axisbelow(True)
    for side in ("top", "right"):
        axes.spines[side].set_visible(False)

    figure.subplots_adjust(left=0.20, right=0.96, top=0.88, bottom=0.13)

    if xmax is None:
        # Figure coordinates, below the x label, so the two never collide.
        figure.text(
            0.5,
            0.025,
            "axis auto-scaled: pass --xmax to compare two charts fairly",
            ha="center",
            fontsize=8,
            color="#a03020",
        )
    figure.savefig(out_path, dpi=CHART_DPI)
    plt.close(figure)

    print(f"wrote {out_path}  ({CHART_SIZE_INCHES[0] * CHART_DPI:.0f}x"
          f"{CHART_SIZE_INCHES[1] * CHART_DPI:.0f} px, dpi={CHART_DPI})")
    print(f"  largest bar: ${highest:,.4f}   x-axis limit: ${limit:,.4f}")
    if xmax is None:
        print(f"  for a comparable pair of charts, rerun both with --xmax {highest * 1.18:.2f}")


# --------------------------------------------------------------------------
# Compare
# --------------------------------------------------------------------------

COMPARE_METRICS = (
    ("run cost, USD", "cost"),
    ("monthly estimate, USD", "monthly"),
    ("median latency, ms", "latency"),
    ("escalated share", "escalated"),
    ("total input tokens", "input"),
)


def print_compare(first: str, second: str, requests_per_day: int, traffic_path: Path) -> None:
    require_run(first)
    require_run(second)

    columns = []
    for run_id in (first, second):
        totals = run_totals(run_id)
        requests_in_file, _ = traffic_size(traffic_path, run_id)
        columns.append(
            {
                "cost": f"${totals['cost_usd']:,.4f}",
                "monthly": f"${monthly_cost(totals['cost_usd'], requests_in_file, requests_per_day):,.2f}",
                "latency": f"{totals['median_latency_ms']:,.0f}",
                "escalated": f"{totals['escalated_share'] * 100:.1f}%",
                "input": f"{totals['input_tokens']:,}",
            }
        )

    label_width = max(len(label) for label, _ in COMPARE_METRICS)
    value_width = max(
        [len(first), len(second)]
        + [len(column[key]) for column in columns for _, key in COMPARE_METRICS]
    )

    print()
    print(f"COMPARE: {first} vs {second}   ({requests_per_day:,} requests/day)")
    print()
    print(f"{'metric':<{label_width}}  {first:>{value_width}}  {second:>{value_width}}")
    print(f"{'-' * label_width}  {'-' * value_width}  {'-' * value_width}")
    for label, key in COMPARE_METRICS:
        print(
            f"{label:<{label_width}}  "
            f"{columns[0][key]:>{value_width}}  {columns[1][key]:>{value_width}}"
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Report LLM cost per feature, extrapolate it, chart it, compare two runs."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--run", metavar="RUN_ID", help="Print the cost table for one run")
    mode.add_argument("--chart", metavar="RUN_ID", help="Write a cost-by-feature bar chart")
    mode.add_argument(
        "--compare", nargs=2, metavar=("RUN_A", "RUN_B"), help="Compare two runs side by side"
    )

    parser.add_argument("--out", type=Path, help="Output PNG path, required with --chart")
    parser.add_argument(
        "--xmax",
        type=float,
        default=None,
        help="Fix the x-axis maximum in USD so two charts stay visually comparable",
    )
    parser.add_argument("--requests-per-day", type=int, default=3000, help="Default: 3000")
    parser.add_argument(
        "--file",
        type=Path,
        default=DEFAULT_TRAFFIC,
        help=f"Traffic file used for the run. Default: {DEFAULT_TRAFFIC.name}",
    )
    args = parser.parse_args()

    if args.chart and args.out is None:
        parser.error("--chart requires --out")
    if args.xmax is not None and args.xmax <= 0:
        parser.error("--xmax must be positive")
    if args.requests_per_day <= 0:
        parser.error("--requests-per-day must be positive")

    db.init_db()

    if args.run:
        print_run_report(args.run, args.requests_per_day, args.file)
    elif args.chart:
        print_chart(args.chart, args.out, args.xmax)
    else:
        print_compare(*args.compare, args.requests_per_day, args.file)


if __name__ == "__main__":
    main()
