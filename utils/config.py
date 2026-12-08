"""Reads settings from config/config.ini. A few can be overridden with
environment variables (AE_BASE_URL, AE_BROWSER, AE_HEADLESS)."""
import configparser
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_cfg = configparser.ConfigParser()
_cfg.read(ROOT / "config" / "config.ini")


def base_url() -> str:
    return os.getenv("AE_BASE_URL", _cfg.get("app", "base_url")).rstrip("/")


def default_browser() -> str:
    return os.getenv("AE_BROWSER", _cfg.get("browser", "default")).lower()


def headless_default() -> bool:
    raw = os.getenv("AE_HEADLESS", _cfg.get("browser", "headless"))
    return str(raw).strip().lower() in ("1", "true", "yes")


def explicit_wait() -> int:
    return _cfg.getint("timeouts", "explicit_wait")


def page_load_timeout() -> int:
    return _cfg.getint("timeouts", "page_load")
