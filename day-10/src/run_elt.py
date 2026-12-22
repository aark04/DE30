import os
from pathlib import Path
import duckdb
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")


def resolve_path(key: str) -> Path:
    """Resolve a path from environment variables relative to BASE_DIR."""
    pass


def main() -> None:
    """Orchestrate DuckDB ELT SQL transformations."""
    pass


if __name__ == "__main__":
    main()
