"""from pathlib import Path
import pandas as pd


def validate(input_path: Path, df: pd.DataFrame | None = None, required_cols: list[str] | None = None) -> None:
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    if df is not None and required_cols:
        normalized_cols = {col.strip().lower().replace(" ", "_") for col in df.columns}
        missing = [col for col in required_cols if col not in normalized_cols]
        if missing:
            raise ValueError(f"Missing required columns: {missing}")
"""

import argparse
from pathlib import Path
import pandas as pd

from config import CLEAN_PARQUET, RAW_CSV, REQUIRED_COLUMNS
from transform import transform


def main(input_path: Path | None, output_path: Path | None) -> None:
    # 1. Make sure we actually have both an input file and an output path
    if input_path is None or output_path is None:
        raise ValueError("Missing input or output path. Set them in .env or pass --input and --output.")

    # 2. Check that the input CSV exists
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    # 3. Read the CSV file into a pandas DataFrame
    df = pd.read_csv(input_path)
    raw_rows = len(df)

    # 4. Normalize column names (e.g. "Transaction ID" -> "transaction_id") and check that all required columns are present
    normalized_cols = {col.strip().lower().replace(" ", "_") for col in df.columns}
    missing = [col for col in REQUIRED_COLUMNS if col not in normalized_cols]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    # 5. Clean/transform the data using the function from day-06
    clean_df = transform(df)

    # 6. Create parent folders if needed, then write the file (overwriting the file makes repeated runs idempotent)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if output_path.suffix.lower() == ".parquet":
        clean_df.to_parquet(output_path, index=False)
    elif output_path.suffix.lower() == ".csv":
        clean_df.to_csv(output_path, index=False)
    else:
        raise ValueError(f"Unsupported output file type: {output_path.suffix}")

    print(f"Saved {len(clean_df)} rows (from {raw_rows} raw rows) to {output_path}")


if __name__ == "__main__":
    # Read optional --input and --output flags from the terminal; 
    # if not passed, use RAW_CSV and CLEAN_PARQUET from config.py
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=RAW_CSV)
    parser.add_argument("--output", type=Path, default=CLEAN_PARQUET)
    args = parser.parse_args()

    main(args.input, args.output)