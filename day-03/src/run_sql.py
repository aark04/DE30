"""Run Day 3 DQL SQL queries against the DuckDB warehouse tables created from Day 1 parquet file based on Dimensional Modeling."""

import os
import sys
from pathlib import Path

import duckdb as db
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")


def run_file(con, sql_path):
    """Execute a single .sql file and return the result as a DataFrame."""
    pass


def main():
    """Connect to warehouse.duckdb and run all .sql files in day-03/sql/dql."""
    pass


if __name__ == "__main__":
    main()
