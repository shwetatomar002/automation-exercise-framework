"""Flow 1 - registration (TC-01, TC-06, TC-07)."""
import pytest

from pages.home_page import HomePage
from utils.account_cleanup import delete_current_account
from utils.data_generator import generate_user
from utils.json_reader import load_json

MESSAGES = load_json("users.json")["messages"]
pytestmark = pytest.mark.flow1


@pytest.mark.smoke
def test_tc01_register_new_user(driver):
    user = generate_user()
    login_page = HomePage(driver).open().go_to_signup_login()
    account = login_page.start_signup(user["name"], user["email"]).register(user)
    try:
        assert account.is_account_created(), "Account-created confirmation not shown"
        home = account.continue_to_home()
        assert home.is_logged_in_as(user["name"]), "User not shown as logged in after registration"
    finally:
        delete_current_account(driver)  # keep the public site clean


@pytest.mark.regression
def test_tc06_register_with_existing_email(driver, registered_user):
    login_page = HomePage(driver).open().go_to_signup_login()
    login_page.attempt_signup("Duplicate Check", registered_user["email"])
    assert login_page.get_signup_error() == MESSAGES["signup_existing_email"]


@pytest.mark.regression
def test_tc07_signup_with_empty_fields(driver):
    login_page = HomePage(driver).open().go_to_signup_login()
    validation_message = login_page.submit_signup_empty()
    assert validation_message, "Browser validation message expected for empty mandatory field"
    assert "/login" in login_page.current_url, "Form must not be submitted"
