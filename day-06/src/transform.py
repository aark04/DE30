"""Transform raw sales records into a clean DataFrame."""

import pandas as pd


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize column names and parse dates/amounts when present."""
    out = df.copy()
    out.columns = [col.strip().lower().replace(" ", "_") for col in out.columns]

    if "order_date" in out.columns:
        out["order_date"] = pd.to_datetime(out["order_date"], errors="coerce")

    if "amount" in out.columns:
        out["amount"] = pd.to_numeric(out["amount"], errors="coerce")

    out = out.drop_duplicates()
    return out