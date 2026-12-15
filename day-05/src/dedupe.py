"""Deduplicate records in DuckDB tables using window functions."""

import os
import sys
from pathlib import Path

import duckdb as db
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def configured_path(name):
    """Resolve a path environment variable relative to BASE_DIR."""
    pass


def dedupe_latest(con, table, key, order_col):
    """Keep the latest row per key in a table and log row counts."""
    pass


def main():
    """Run deduplication on the target table."""
    pass


if __name__ == "__main__":
    target = sys.argv[-1] if len(sys.argv) > 1 else ""
    main()