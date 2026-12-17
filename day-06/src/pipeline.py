"""Run the extract -> transform -> load pipeline using config paths."""

import logging

from config import CLEAN_PARQUET, RAW_CSV, WAREHOUSE
from extract import extract
from load import load
from transform import transform


def main() -> None:
    """Execute pipeline stages in order."""
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.info("Extracting from %s", RAW_CSV)
    df = extract(RAW_CSV)

    logging.info("Transforming %d rows", len(df))
    df = transform(df)

    logging.info("Loading Parquet to %s and warehouse %s", CLEAN_PARQUET, WAREHOUSE)
    load(df, CLEAN_PARQUET, WAREHOUSE)
    logging.info("Pipeline complete")


if __name__ == "__main__":
    main()