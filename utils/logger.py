"""One log file per test run, written to logs/run_<timestamp>.log."""
import logging
import time

from utils.config import ROOT

_configured = False
LOG_FILE = None


def get_logger(name: str) -> logging.Logger:
    global _configured, LOG_FILE
    if not _configured:
        log_dir = ROOT / "logs"
        log_dir.mkdir(exist_ok=True)
        LOG_FILE = log_dir / f"run_{time.strftime('%Y%m%d_%H%M%S')}.log"
        handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)-7s | %(name)s | %(message)s"))
        root = logging.getLogger("ae")
        root.setLevel(logging.DEBUG)
        root.addHandler(handler)
        _configured = True
    return logging.getLogger(f"ae.{name}")
