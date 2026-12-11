"""Run Day 3 DQL SQL queries against the DuckDB warehouse tables."""

import os
import sys
from pathlib import Path

import duckdb as db
from dotenv import load_dotenv
from sql_logging.logging import configure_logger

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")
logger = configure_logger(__name__, BASE_DIR / "logs" / "sql.log")

def run_file(con, sql_path):
    """Execute a single .sql file and return the result as a DataFrame."""
    query = Path(sql_path).read_text()
    return con.sql(query).df()

def main():
    """Connect to warehouse.duckdb and run all .sql files in day-03/sql/dql."""
    raw_db = os.getenv("DB_PATH")
    if not raw_db:
        raise ValueError("DB_PATH must be set in day-03/.env")

    db_path = (BASE_DIR / raw_db).resolve()
    sql_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE_DIR / "sql" / "dql"

    con = db.connect(str(db_path), read_only=True)
    try:
        for path in sorted(sql_dir.glob("*.sql")):
            logger.info(f"Running {path.name}")
            df = run_file(con, path)
            logger.info(f"{path.name} returned {len(df)} rows")
            print(f"\n--- {path.name}\n{df}\n")
    finally:
        con.close()

if __name__ == "__main__":
    main()
