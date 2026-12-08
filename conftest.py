"""Shared fixtures: browser option, driver start/stop, failure screenshots and a
module-scoped registered user for the login/logout and duplicate-signup tests."""
import time

import pytest

from pages.home_page import HomePage
from utils import config
from utils.account_cleanup import delete_current_account
from utils.data_generator import generate_user
from utils.driver_factory import SUPPORTED, browser_info, create_driver
from utils.logger import get_logger

log = get_logger("conftest")
SCREENSHOT_DIR = config.ROOT / "reports" / "screenshots"


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default=config.default_browser(),
                     choices=SUPPORTED, help="Browser to run the tests in (chrome or firefox)")
    parser.addoption("--headless", action="store_true", default=config.headless_default(),
                     help="Run the browser without a visible window")


@pytest.fixture
def driver(request):
    """A fresh browser for every test, closed afterwards."""
    browser = request.config.getoption("--browser")
    drv = create_driver(browser, request.config.getoption("--headless"))
    log.info("START %s | %s", request.node.nodeid, browser_info(drv))
    yield drv
    log.info("END   %s", request.node.nodeid)
    drv.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Saves a screenshot when the test body fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv is not None:
            SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
            safe = item.nodeid.replace("/", "_").replace("::", "__").replace("[", "_").replace("]", "")
            path = SCREENSHOT_DIR / f"{safe}_{time.strftime('%Y%m%d_%H%M%S')}.png"
            try:
                drv.save_screenshot(str(path))
                log.error("FAILED %s | screenshot: %s | url: %s", item.nodeid, path, drv.current_url)
            except Exception as exc:  # the browser may already be gone
                log.error("Could not save screenshot for %s: %s", item.nodeid, exc)


@pytest.fixture(scope="module")
def registered_user(request):
    """Registers one synthetic account for the module, deletes it afterwards.
    Uses its own browser so that tests stay independent of each other."""
    drv = create_driver(request.config.getoption("--browser"), request.config.getoption("--headless"))
    user = generate_user()
    log.info("Creating module user %s", user["email"])
    try:
        login_page = HomePage(drv).open().go_to_signup_login()
        account = login_page.start_signup(user["name"], user["email"]).register(user)
        assert account.is_account_created(), "Set-up failed: account was not created"
        account.continue_to_home().logout()
    except Exception:
        drv.quit()
        raise
    yield user
    try:
        HomePage(drv).open().go_to_signup_login().login(user["email"], user["password"])
        delete_current_account(drv)
    except Exception as exc:
        log.warning("Module user clean-up failed: %s", exc)
    finally:
        drv.quit()
