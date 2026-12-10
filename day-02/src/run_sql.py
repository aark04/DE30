"""Run SQL query files against a DuckDB view backed by Day 1 Parquet data."""

import os
import sys
from pathlib import Path

import duckdb
from dotenv import load_dotenv

# Load PARQUET_PATH from day-02/.env regardless of the current working directory
BASE_DIR = Path(__file__).resolve().parents[1]  # Resolves to DE30/day-02
load_dotenv(BASE_DIR / ".env")


def run_file(con, sql_path):
    """Execute a single .sql file against DuckDB and return the result as a DataFrame."""
    query = Path(sql_path).read_text()
    return con.sql(query).df()

def main():
    """Connect to DuckDB, register the sales view from .env, and run all .sql files."""
    raw_parquet_path = os.getenv("PARQUET_PATH")
    if not raw_parquet_path:
        raise ValueError("PARQUET_PATH is not set in day-02/.env")

    parquet_path = (BASE_DIR / raw_parquet_path).resolve()

    con = duckdb.connect()
    con.sql(f"CREATE VIEW sales AS SELECT * FROM '{parquet_path}'")

    for path in sorted(Path(sys.argv[1]).glob("*.sql")):
        print(f"--- {path.name}")
        print(run_file(con, path))
        print()


if __name__ == "__main__":
    main()
