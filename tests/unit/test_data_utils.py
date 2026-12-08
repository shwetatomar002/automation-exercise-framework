"""Offline checks of the helper code (no browser, no internet)."""
import pytest

from utils.data_generator import generate_user
from utils.json_reader import load_json

pytestmark = pytest.mark.unit
REQUIRED = {"title", "name", "first_name", "last_name", "email", "password", "birth_day",
            "birth_month", "birth_year", "company", "address", "address2", "country",
            "state", "city", "zipcode", "mobile"}


def test_generated_user_has_all_registration_fields():
    assert REQUIRED <= set(generate_user())


def test_generated_emails_are_unique_and_synthetic():
    emails = {generate_user()["email"] for _ in range(200)}
    assert len(emails) == 200
    assert all(e.endswith("@example.com") for e in emails)


def test_generated_values_are_plain_text():
    user = generate_user()
    assert user["first_name"].isalpha() and user["last_name"].isalpha()
    assert user["mobile"].isdigit() and len(user["mobile"]) == 10


def test_json_data_files_load():
    users = load_json("users.json")
    assert users["messages"]["login_error"] and users["login_negative"]
    assert load_json("products.json")["search_matching"]


def test_missing_json_file_gives_clear_error():
    with pytest.raises(FileNotFoundError):
        load_json("does_not_exist.json")
