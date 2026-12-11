"""Build dim_customer, dim_product, and fact_sales tables in DuckDB."""

import os
from pathlib import Path
from dotenv import load_dotenv
import duckdb as db

BASE_DIR = Path(__file__).resolve().parents[1]  # Resolves to DE30/day-03
load_dotenv(BASE_DIR / ".env")

def configured_path(name):
    value = os.getenv(name)
    if not value:
        raise ValueError(f"{name} must be set in {BASE_DIR / '.env'}")
    path = Path(value).expanduser()
    return path if path.is_absolute() else (BASE_DIR / path).resolve()

def build_tables(con, parquet_path):
    con.sql(f"CREATE OR REPLACE TEMP VIEW clean_sales AS SELECT * FROM '{parquet_path}'")

    # 2. Run each table-creation .sql file in day-03/sql/ddl/
    ddl_dir = BASE_DIR / "sql" / "ddl"
    for sql_file in sorted(ddl_dir.glob("*.sql")):
        con.sql(sql_file.read_text())

    # 3. Print row counts to verify the tables match your source file
    print("Parquet rows :", con.sql(f"SELECT COUNT(*) FROM '{parquet_path}'").fetchall()[0][0])
    print("fact_sales   :", con.sql("SELECT COUNT(*) FROM fact_sales").fetchall()[0][0])
    print("dim_customer :", con.sql("SELECT COUNT(*) FROM dim_customer").fetchall()[0][0])
    print("dim_product  :", con.sql("SELECT COUNT(*) FROM dim_product").fetchall()[0][0])


def main():
    parquet_path = configured_path("PARQUET_PATH")
    db_path = configured_path("DB_PATH")
    db_path.parent.mkdir(parents=True, exist_ok=True)

    con = db.connect(str(db_path))
    try:
        build_tables(con, parquet_path)
    finally:
        con.close()

if __name__ == "__main__":
    main()
