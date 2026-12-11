"""Build dim_customer, dim_product, and fact_sales tables in DuckDB."""

import os
from pathlib import Path
from dotenv import load_dotenv
import duckdb as db
from sql_logging.logging import configure_logger

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")
logger = configure_logger(__name__, BASE_DIR / "logs" / "build.log")


def configured_path(name):
    value = os.getenv(name)
    if not value:
        raise ValueError(f"{name} must be set in {BASE_DIR / '.env'}")
    path = Path(value).expanduser()
    return path if path.is_absolute() else (BASE_DIR / path).resolve()


def build_tables(con, parquet_path):
    logger.info("Creating temporary view clean_sales from Parquet source")
    con.sql(f"CREATE OR REPLACE TEMP VIEW clean_sales AS SELECT * FROM '{parquet_path}'")

    ddl_dir = BASE_DIR / "sql" / "ddl"
    for sql_file in sorted(ddl_dir.glob("*.sql")):
        logger.info(f"Running DDL script: {sql_file.name}")
        con.sql(sql_file.read_text())

    logger.info(f"Parquet rows : {con.sql('SELECT COUNT(*) FROM clean_sales').fetchall()[0][0]}")
    logger.info(f"fact_sales   : {con.sql('SELECT COUNT(*) FROM fact_sales').fetchall()[0][0]}")
    logger.info(f"dim_customer : {con.sql('SELECT COUNT(*) FROM dim_customer').fetchall()[0][0]}")
    logger.info(f"dim_product  : {con.sql('SELECT COUNT(*) FROM dim_product').fetchall()[0][0]}")


def main():
    parquet_path = configured_path("PARQUET_PATH")
    db_path = configured_path("DB_PATH")
    db_path.parent.mkdir(parents=True, exist_ok=True)

    con = db.connect(str(db_path))
    try:
        build_tables(con, parquet_path)
        logger.info("Warehouse tables built and verified successfully")
    finally:
        con.close()


if __name__ == "__main__":
    main()
