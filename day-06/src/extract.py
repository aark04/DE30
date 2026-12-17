"""Extract raw data from a CSV path."""

from pathlib import Path
import pandas as pd


def extract(csv_path: Path) -> pd.DataFrame:
    """Read CSV file into a DataFrame."""
    return pd.read_csv(csv_path)