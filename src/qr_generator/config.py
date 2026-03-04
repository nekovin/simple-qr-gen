import sys
from pathlib import Path

if getattr(sys, "frozen", False):
    PROJ_ROOT = Path(sys.executable).resolve().parent
else:
    PROJ_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJ_ROOT / "data"
INPUT_DATA_DIR = DATA_DIR / "input"
OUTPUT_DATA_DIR = DATA_DIR / "qr-codes"