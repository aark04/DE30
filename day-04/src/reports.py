"""Run named SQL reports against the DuckDB warehouse and export CSVs."""

import argparse
import os
from pathlib import Path

import duckdb as db
from dotenv import load_dotenv

from sql_logging.logging import configure_logger

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")
logger = configure_logger(__name__, BASE_DIR / "logs" / "reports.log")


def configured_path(name):
    """Resolve a path environment variable relative to BASE_DIR."""
    value = os.getenv(name)
    if not value:
        raise ValueError(f"{name} must be set in {BASE_DIR / '.env'}")
    path = Path(value).expanduser()
    return path if path.is_absolute() else (BASE_DIR / path).resolve()


def resolve_out_dir(out_dir=None):
    """Resolve the report output folder relative to BASE_DIR."""
    if not out_dir:
        return BASE_DIR / "reports"
    path = Path(out_dir).expanduser()
    return path if path.is_absolute() else (BASE_DIR / path).resolve()


def run_report(name, db_path=None, out_dir=None):
    """Execute sql/reports/<name>.sql read-only and save a CSV report."""
    resolved_db = configured_path("DB_PATH") if db_path is None else Path(db_path)
    resolved_out = resolve_out_dir(out_dir)
    sql_path = BASE_DIR / "sql" / "reports_queries" / f"{name}.sql"

    logger.info("Starting report '%s' from %s", name, sql_path)
    sql = sql_path.read_text(encoding="utf-8")
    resolved_db.parent.mkdir(parents=True, exist_ok=True)

    con = db.connect(str(resolved_db), read_only=True)
    try:
        df = con.sql(sql).df()
    finally:
        con.close()

    resolved_out.mkdir(parents=True, exist_ok=True)
    csv_path = resolved_out / f"{name}.csv"
    df.to_csv(csv_path, index=False)
    logger.info("Saved %d rows to %s", len(df), csv_path)
    return df


def main():
    """Parse CLI arguments and run the requested report."""
    parser = argparse.ArgumentParser(description="Run a Day 4 SQL report.")
    parser.add_argument("--report", required=True, help="Report name without .sql")
    parser.add_argument(
        "--out-dir",
        default="reports",
        help="Output folder relative to day-04 (default: reports)",
    )
    args = parser.parse_args()
    print(run_report(args.report, out_dir=args.out_dir))


if __name__ == "__main__":
    main()