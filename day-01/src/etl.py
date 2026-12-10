"""
ETL (Extract, Transform, Load) module for processing sales data.
This module reads a CSV file containing sales data, transforms the data by cleaning and standardizing it, 
and then writes the transformed data to a Parquet file.
"""
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv

from etl_logging.logging import configure_logger


BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(dotenv_path=BASE_DIR / ".env")

logger = configure_logger(__name__, BASE_DIR / "logs" / "etl.log")

def configured_path(name):
    value = os.getenv(name)
    if not value:
        raise ValueError(f"{name} must be set in {BASE_DIR / '.env'}")
    path = Path(value).expanduser()
    return path if path.is_absolute() else (BASE_DIR / path).resolve()


INPUT_PATH = configured_path("INPUT_PATH")
OUTPUT_PATH = configured_path("OUTPUT_PATH")


def extract(path):
    """
    Extracts data from a CSV file and returns a pandas DataFrame.
    Args:
        path (str or Path): The path to the CSV file.
    Returns:
        pandas.DataFrame: The extracted data.
    """
    return pd.read_csv(path, header=0, sep=",", encoding="utf-8")


def transform(df):
    # 1. Cleaning column names
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

    # 2. Remove exact duplicates and fix date type
    df = df.drop_duplicates()
    df["transaction_date"] = pd.to_datetime(df["transaction_date"], errors="coerce")

    # 3. Recover missing prices and totals with math, then drop unrecoverable rows
    df["price_per_unit"] = df["price_per_unit"].fillna(df["total_spent"] / df["quantity"])
    df["total_spent"] = df["total_spent"].fillna(df["price_per_unit"] * df["quantity"])
    df = df.dropna(subset=["quantity", "total_spent"])

    # 4. Fill missing text values and standardize formatting (lowercase + trim spaces)
    text_cols = ["category", "item", "payment_method", "location"]
    for col in text_cols:
        df[col] = df[col].fillna("unknown").str.strip().str.lower()

    # 5. Derive simple new columns
    df["order_year"] = df["transaction_date"].dt.year
    df["is_high_value"] = df["total_spent"] > 100

    return df

def load(df, out_path=OUTPUT_PATH):
    df.to_parquet(out_path, index=False)

def main():
    logger.info("Starting ETL")
    try:
        df = extract(INPUT_PATH)
        logger.info("Extracted %d rows from %s", len(df), INPUT_PATH)
        transformed_df = transform(df)
        logger.info("Transformed %d rows", len(transformed_df))
        load(transformed_df, OUTPUT_PATH)
        logger.info("Wrote %d rows to %s", len(transformed_df), OUTPUT_PATH)
    except Exception:
        logger.exception("ETL failed")
        raise


if __name__ == "__main__":
    main()
