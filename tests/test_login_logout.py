"""Flow 1 - login and logout (TC-02 to TC-05). Negative data comes from data/users.json."""
import pytest

from pages.home_page import HomePage
from utils.json_reader import load_json

DATA = load_json("users.json")
pytestmark = pytest.mark.flow1


@pytest.mark.smoke
def test_tc02_login_with_valid_credentials(driver, registered_user):
    home = HomePage(driver).open().go_to_signup_login().login(
        registered_user["email"], registered_user["password"])
    assert home.is_logged_in_as(registered_user["name"])


@pytest.mark.smoke
def test_tc03_logout(driver, registered_user):
    home = HomePage(driver).open().go_to_signup_login().login(
        registered_user["email"], registered_user["password"])
    login_page = home.logout()
    assert login_page.is_loaded(), "Login page should be shown after logout"
    assert not login_page.is_logged_in(), "Logged-in indicator must be gone after logout"


@pytest.mark.regression
def test_tc04_login_with_wrong_password(driver, registered_user):
    login_page = HomePage(driver).open().go_to_signup_login().attempt_login(
        registered_user["email"], DATA["wrong_password"])
    assert login_page.get_login_error() == DATA["messages"]["login_error"]
    assert not login_page.is_logged_in()


@pytest.mark.regression
@pytest.mark.parametrize("case", DATA["login_negative"], ids=lambda c: c["id"])
def test_tc05_login_with_unregistered_email(driver, case):
    login_page = HomePage(driver).open().go_to_signup_login().attempt_login(
        case["email"], case["password"])
    assert login_page.get_login_error() == DATA["messages"]["login_error"]
    assert not login_page.is_logged_in()
