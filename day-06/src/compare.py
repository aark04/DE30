"""Compare SQL queries in sql/ against pandas on CLEAN_PARQUET."""

import duckdb as db
import pandas as pd
from pandas.testing import assert_frame_equal

from config import CLEAN_PARQUET, ROOT

SQL_DIR = (ROOT / "sql").resolve()


def pandas_queries(df: pd.DataFrame) -> dict[str, tuple[pd.DataFrame, list[str]]]:
    return {
        "q1_filter_columns": (
            df.loc[df["total_spent"] > 0, ["transaction_id", "location", "total_spent"]],
            ["transaction_id"],
        ),
        "q2_count_per_group": (
            df.groupby("location", dropna=False).size().reset_index(name="row_count"),
            ["location"],
        ),
        "q3_sum_per_group": (
            df.groupby("location", dropna=False)["total_spent"].sum().reset_index(name="total_amount"),
            ["location"],
        ),
        "q4_row_number": (
            df.assign(
                rn=df.sort_values(["location", "total_spent"], ascending=[True, False])
                .groupby("location", dropna=False)
                .cumcount()
                + 1
            )[["transaction_id", "location", "rn"]],
            ["transaction_id"],
        ),
        "q5_lag_previous": (
            df.sort_values("transaction_id").assign(
                prev_amount=lambda x: x.groupby("location", dropna=False)["total_spent"].shift(1)
            )[["transaction_id", "location", "prev_amount"]],
            ["transaction_id"],
        ),
    }


def main() -> None:
    df = pd.read_parquet(CLEAN_PARQUET)
    expected = pandas_queries(df)

    with db.connect() as con:
        con.register("sales", df)
        for path in sorted(SQL_DIR.glob("*.sql")):
            sql = path.read_text(encoding="utf-8").strip().rstrip(";")
            sql_df = con.sql(sql).df()
            pd_df, sort_cols = expected[path.stem]

            assert_frame_equal(
                sql_df.sort_values(sort_cols).reset_index(drop=True),
                pd_df.sort_values(sort_cols).reset_index(drop=True),
                check_dtype=False,
            )
            print(f"{path.stem}: match")


if __name__ == "__main__":
    main()