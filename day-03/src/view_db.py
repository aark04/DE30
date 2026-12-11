"""Open DuckDB's local browser UI to inspect warehouse.duckdb safely."""

import os
import time
from pathlib import Path

import duckdb as db
from dotenv import load_dotenv
from sql_logging.logging import configure_logger

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")
logger = configure_logger(__name__, BASE_DIR / "logs" / "view.log")


def main():
    raw_db = os.getenv("DB_PATH")
    if not raw_db:
        raise ValueError("DB_PATH must be set in day-03/.env")

    db_path = (BASE_DIR / raw_db).resolve()

    con = db.connect()
    con.sql(f"ATTACH '{db_path}' AS warehouse (READ_ONLY)")
    con.sql("USE warehouse")
    con.sql("CALL start_ui()")

    logger.info("DuckDB UI running in browser. Press Ctrl + C to stop.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("Closing DuckDB UI...")
    finally:
        con.close()


if __name__ == "__main__":
    main()
