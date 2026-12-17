"""Load transformed data to Parquet and DuckDB."""

from pathlib import Path
import duckdb as db
import pandas as pd


def load(df: pd.DataFrame, parquet_path: Path, warehouse_path: Path | None = None) -> None:
    """Write DataFrame to Parquet and optionally refresh fact_sales in DuckDB."""
    parquet_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(parquet_path, index=False)

    if warehouse_path is not None:
        warehouse_path.parent.mkdir(parents=True, exist_ok=True)
        con = db.connect(str(warehouse_path))
        try:
            con.register("sales_df", df)
            con.execute("CREATE OR REPLACE TABLE fact_sales AS SELECT * FROM sales_df")
        finally:
            con.close()