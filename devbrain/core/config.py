from pathlib import Path

BASE_DIR = Path.home() / ".devbrain"
DB_PATH  = BASE_DIR / "devbrain.db"

def ensure_dirs():
    BASE_DIR.mkdir(parents=True, exist_ok=True)