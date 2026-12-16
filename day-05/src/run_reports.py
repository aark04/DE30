"""Run SQL reports from day-05/sql/report_queries/ and export CSVs to day-05/data/."""

import csv
import os
import sys
from pathlib import Path

import duckdb as db
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from sql_logging.logging import configure_logger

REPORTS_DIR = BASE_DIR / "sql" / "report_queries"
OUTPUT_DIR = BASE_DIR / "data"
load_dotenv(BASE_DIR / ".env")
log = configure_logger("run_reports", BASE_DIR / "logs" / "reports.log")

DEFAULT_REPORTS = [
    "top_per_group.sql",
    "running_total.sql",
    "change_vs_previous.sql",
]


def configured_path(name: str, default_rel: str) -> Path:
    """Resolve a path environment variable relative to BASE_DIR."""
    value = os.getenv(name, default_rel)
    path = Path(value).expanduser()
    return path if path.is_absolute() else (BASE_DIR / path).resolve()


def get_report_files() -> list[str]:
    """Read comma-separated REPORT_FILES from .env, or fall back to defaults."""
    raw = os.getenv("REPORT_FILES", "").strip()
    if not raw:
        return DEFAULT_REPORTS.copy()
    files = [name.strip() for name in raw.split(",") if name.strip()]
    return files or DEFAULT_REPORTS.copy()


def write_csv(csv_path: Path, columns: list[str], rows: list[tuple]) -> None:
    """Write query headers and rows to a CSV file."""
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(rows)


def run_report(con, filename: str) -> Path:
    """Log before running a report, write results to CSV, and log row count."""
    report_path = REPORTS_DIR / filename
    csv_path = OUTPUT_DIR / f"{Path(filename).stem}.csv"
    log.info("starting report %s from %s", filename, report_path)

    sql_text = report_path.read_text(encoding="utf-8")
    result = con.sql(sql_text)
    columns = [desc[0] for desc in result.description]
    rows = result.fetchall()

    write_csv(csv_path, columns, rows)
    log.info("completed report %s (%d rows -> %s)", filename, len(rows), csv_path)
    return csv_path


def main() -> None:
    """Connect to the warehouse, run configured SQL reports, and close."""
    db_path = configured_path("DB_PATH", "../day-03/data/warehouse.duckdb")
    report_files = get_report_files()
    log.info("connecting to warehouse at %s", db_path)

    con = db.connect(str(db_path))
    try:
        for report_name in report_files:
            run_report(con, report_name)
    finally:
        con.close()
        log.info("closed warehouse connection")


if __name__ == "__main__":
    main()