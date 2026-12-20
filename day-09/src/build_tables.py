import os
from pathlib import Path
import duckdb as db
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")


def env_path(key: str) -> Path:
    val = os.getenv(key)
    if not val:
        raise ValueError(f"Missing {key}")
    p = Path(val).expanduser()
    return p if p.is_absolute() else (BASE_DIR / p).resolve()

def main() -> None:
    parquet = env_path("CLEAN_PARQUET_PATH").as_posix().replace("'", "''")
    db_path = env_path("WAREHOUSE_DB_PATH")
    sql_dir = BASE_DIR / "sql" / "model"
    db_path.parent.mkdir(parents=True, exist_ok=True)

    sql_files = sorted(sql_dir.glob("*.sql"), key=lambda p: (p.stem.startswith("fact_"), p.name))

    with db.connect(str(db_path)) as con:
        con.sql(f"CREATE OR REPLACE TEMP VIEW clean_sales AS SELECT * FROM '{parquet}'")
        for path in sql_files:
            con.sql(path.read_text(encoding="utf-8"))
        print("fact_sales rows:", con.execute("SELECT COUNT(*) FROM fact_sales").fetchone()[0])


if __name__ == "__main__":
    main()