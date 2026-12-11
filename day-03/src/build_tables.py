"""Build dimension and fact tables in DuckDB from Day 01 Parquet data."""

import os
from pathlib import Path
import duckdb
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")

def build_tables(con, source_path):
    """Create dimension and fact tables."""
    pass

def main():
    """Connect to DuckDB warehouse and build tables."""
    pass

if __name__ == "__main__":
    main()
