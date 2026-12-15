"""Deduplicate records in DuckDB tables using window functions."""

import logging
import os
import sys
from pathlib import Path

import duckdb as db
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")
log = logging.getLogger(__name__)


def configured_path(name):
    """Resolve a path environment variable relative to BASE_DIR."""
    value = os.getenv(name)
    if not value:
        raise ValueError(f"{name} must be set in {BASE_DIR / '.env'}")
    path = Path(value).expanduser()
    return path if path.is_absolute() else (BASE_DIR / path).resolve()


def dedupe_latest(con, table, key, order_col):
    """Keep the latest row per key in a table and log row counts."""
    [(before,)] = con.sql(f"SELECT COUNT(*) FROM {table}").fetchall()

    sql_text = (BASE_DIR / "sql" / "dedupe_latest.sql").read_text(encoding="utf-8")
    con.sql(sql_text.format(table=table, key=key, order_col=order_col))

    [(after,)] = con.sql(f"SELECT COUNT(*) FROM {table}").fetchall()
    log.info("dedupe %s: %d -> %d rows", table, before, after)
    return after


def main():
    """Run deduplication on the target table and log completion."""
    logging.basicConfig(level=logging.INFO)
    table = sys.argv[1] if len(sys.argv) > 1 else "staging_sales"
    key = sys.argv[2] if len(sys.argv) > 2 else "transaction_id"
    order_col = sys.argv[3] if len(sys.argv) > 3 else "transaction_date"

    db_path = configured_path("DB_PATH")
    db_path.parent.mkdir(parents=True, exist_ok=True)

    con = db.connect(str(db_path))
    try:
        remaining = dedupe_latest(con, table, key, order_col)
        log.info("finished dedupe on %s (%d rows remaining)", table, remaining)
    finally:
        con.close()


if __name__ == "__main__":
    main()