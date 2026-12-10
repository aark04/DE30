"""Run SQL query files against a DuckDB view backed by Day 1 Parquet data."""

import os
import sys
from pathlib import Path

import duckdb
from dotenv import load_dotenv
from sql_logging.logging import configure_logger


BASE_DIR = Path(__file__).resolve().parents[1]  # Resolves to DE30/day-02
load_dotenv(BASE_DIR / ".env")
logger = configure_logger("day-02.sql", BASE_DIR / "logs" / "sql.log")


def run_file(con, sql_path):
    """Execute a single .sql file against DuckDB and return the result as a DataFrame."""
    query = Path(sql_path).read_text()
    return con.sql(query).df()


def main():
    """Connect to DuckDB, register the sales view from .env, and run all .sql files."""
    raw_parquet_path = os.getenv("PARQUET_PATH")
    if not raw_parquet_path:
        logger.error("PARQUET_PATH is not set in day-02/.env")
        raise ValueError("PARQUET_PATH is not set in day-02/.env")

    parquet_path = (BASE_DIR / raw_parquet_path).resolve()
    sql_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE_DIR / "sql"

    con = duckdb.connect()
    try:
        con.sql(f"CREATE VIEW sales AS SELECT * FROM '{parquet_path}'")
        for path in sorted(sql_dir.glob("*.sql")):
            logger.info(f"Running {path.name}")
            df = run_file(con, path)
            logger.info(f"{path.name} returned {len(df)} rows")
            print(f"\n--- {path.name}\n{df}\n")
    finally:
        con.close()


if __name__ == "__main__":
    main()
