"""Benchmark CSV vs. Parquet size and read speed using config paths."""

from pathlib import Path
import time
import pandas as pd

from config import CLEAN_PARQUET, RAW_CSV


def benchmark(csv_path: Path, parquet_path: Path) -> None:
    """Print file sizes and read times for CSV and Parquet."""
    print("CSV size (MB):", csv_path.stat().st_size / 1e6)
    print("Parquet size (MB):", parquet_path.stat().st_size / 1e6)

    start = time.perf_counter()
    pd.read_csv(csv_path)
    print("CSV read (s):", time.perf_counter() - start)

    start = time.perf_counter()
    pd.read_parquet(parquet_path)
    print("Parquet read (s):", time.perf_counter() - start)


if __name__ == "__main__":
    benchmark(RAW_CSV, CLEAN_PARQUET)