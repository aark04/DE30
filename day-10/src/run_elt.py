'''Run the DuckDB ELT pipeline (raw -> staging -> clean).'''

import os
from pathlib import Path
import duckdb
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")


def resolve_path(key: str) -> Path:
    '''Resolve an env path relative to BASE_DIR if not absolute.'''
    p = Path(os.environ[key]).expanduser()
    return p if p.is_absolute() else (BASE_DIR / p).resolve()


def main() -> None:
    '''Execute SQL ELT steps in order and print row counts.'''
    sql_dir = BASE_DIR / "sql" / "elt"
    db_path = resolve_path("ELT_DB_PATH")
    raw_csv = resolve_path("RAW_SALES_CSV").as_posix()

    db_path.parent.mkdir(parents=True, exist_ok=True)

    with duckdb.connect(str(db_path)) as con:
        con.execute("SET VARIABLE raw_csv = ?", [raw_csv])

        for path in sorted(sql_dir.glob("*.sql")):
            print(f"Running {path.name}...")
            con.execute(path.read_text(encoding="utf-8"))

        for tbl in ("raw_sales", "stg_sales", "clean_sales"):
            cnt = con.execute(f"SELECT COUNT(*) FROM {tbl}").fetchone()[0]
            print(f"{tbl}: {cnt}")


if __name__ == "__main__":
    main()
