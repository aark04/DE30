import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = BASE_DIR.parent

# Load .env from REPO_ROOT if present, otherwise BASE_DIR
if (REPO_ROOT / ".env").exists():
    load_dotenv(REPO_ROOT / ".env")
elif (BASE_DIR / ".env").exists():
    load_dotenv(BASE_DIR / ".env")
else:
    load_dotenv()


def _env_path(env_var: str) -> Path | None:
    raw_val = (os.getenv(env_var) or "").strip()
    if not raw_val:
        return None
    p = Path(raw_val)
    return p if p.is_absolute() else (BASE_DIR / p).resolve()


RAW_CSV: Path | None = _env_path("RAW_CSV_PATH")
CLEAN_PARQUET: Path | None = _env_path("CLEAN_PARQUET_PATH")

REQUIRED_COLUMNS = ["transaction_id", "transaction_date", "total_spent"]