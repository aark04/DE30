"""Run named SQL reports against the DuckDB warehouse and export CSVs."""

import argparse
import os
from pathlib import Path

import duckdb as db
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def configured_path(name):
    """Resolve a path environment variable relative to BASE_DIR."""
    pass


def run_report(name, db_path=None, out_dir=None):
    """Execute sql/reports/<name>.sql against the warehouse and save a CSV."""
    pass


def main():
    """Parse CLI arguments and run the requested report."""
    pass


if __name__ == "__main__":
    main()