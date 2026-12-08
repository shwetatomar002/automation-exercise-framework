import json

from utils.config import ROOT

DATA_DIR = ROOT / "data"


def load_json(filename: str):
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Test data file not found: {path}")
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)
