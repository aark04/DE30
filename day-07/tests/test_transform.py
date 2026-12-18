import pandas as pd
from pandas.api.types import is_datetime64_any_dtype

from transform import transform


def test_column_names_are_snake_case():
    df = pd.DataFrame({
        "Transaction ID": ["T1"],
        "Order Date": ["2026-11-01"],
        "Total Spent": [25.0],
    })
    out = transform(df)
    assert list(out.columns) == ["transaction_id", "order_date", "total_spent"]


def test_duplicates_are_removed():
    df = pd.DataFrame({
        "Transaction ID": ["T1", "T1"],
        "Order Date": ["2026-11-01", "2026-11-01"],
        "Total Spent": [25.0, 25.0],
    })
    out = transform(df)
    assert len(out) == 1
    df = df.drop_duplicates()


def test_date_column_has_date_type():
    df = pd.DataFrame({
        "Transaction ID": ["T1"],
        "Order Date": ["2026-11-01"],
        "Total Spent": [25.0],
    })
    out = transform(df)
    assert is_datetime64_any_dtype(out["order_date"])