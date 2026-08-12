from __future__ import annotations

import sqlite3
from datetime import datetime, timezone
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "costs.db"

# One row per API call. cache_write / cache_read hold the cache token counts
# that the cost formula prices separately from fresh input tokens.
SCHEMA = """
CREATE TABLE IF NOT EXISTS llm_calls (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    ts            TEXT    NOT NULL,
    run_id        TEXT    NOT NULL,
    feature       TEXT    NOT NULL,
    model         TEXT    NOT NULL,
    input_tokens  INTEGER NOT NULL,
    cache_write   INTEGER NOT NULL,
    cache_read    INTEGER NOT NULL,
    output_tokens INTEGER NOT NULL,
    latency_ms    INTEGER NOT NULL,
    cost_usd      REAL    NOT NULL,
    escalated     INTEGER NOT NULL DEFAULT 0
)
"""

# Reports group by run, so keep that lookup cheap.
INDEX = "CREATE INDEX IF NOT EXISTS idx_llm_calls_run_id ON llm_calls (run_id)"

INSERT = """
INSERT INTO llm_calls (
    ts, run_id, feature, model,
    input_tokens, cache_write, cache_read, output_tokens,
    latency_ms, cost_usd, escalated
) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
"""


def connect() -> sqlite3.Connection:
    """Open a connection to costs.db. The caller is responsible for closing it."""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> None:
    """Create costs.db and the llm_calls table. Safe to call repeatedly."""
    connection = connect()
    try:
        with connection:
            connection.execute(SCHEMA)
            connection.execute(INDEX)
    finally:
        connection.close()


def insert_call(
    *,
    run_id: str,
    feature: str,
    model: str,
    input_tokens: int,
    cache_write: int,
    cache_read: int,
    output_tokens: int,
    latency_ms: int,
    cost_usd: float,
    escalated: bool = False,
    ts: str | None = None,
) -> int:
    """Write one row into llm_calls and return its id."""
    timestamp = ts if ts is not None else datetime.now(timezone.utc).isoformat()

    connection = connect()
    try:
        with connection:
            cursor = connection.execute(
                INSERT,
                (
                    timestamp,
                    run_id,
                    feature,
                    model,
                    int(input_tokens),
                    int(cache_write),
                    int(cache_read),
                    int(output_tokens),
                    int(latency_ms),
                    float(cost_usd),
                    int(bool(escalated)),
                ),
            )
        return int(cursor.lastrowid)
    finally:
        connection.close()


if __name__ == "__main__":
    init_db()
    print(f"Ready: {DB_PATH}")
