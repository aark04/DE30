"""Load required paths from .env and expose resolved project paths."""

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")


def _resolve_required_path(env_var: str) -> Path:
    """Resolve a required env path relative to ROOT, raising ValueError if missing."""
    raw = os.getenv(env_var, "").strip()
    if not raw:
        raise ValueError(f"Missing required environment variable '{env_var}' in .env")

    path = Path(raw).expanduser()
    return path if path.is_absolute() else (ROOT / path).resolve()


RAW_CSV = _resolve_required_path("RAW_CSV")
CLEAN_PARQUET = _resolve_required_path("CLEAN_PARQUET")
WAREHOUSE = _resolve_required_path("WAREHOUSE")