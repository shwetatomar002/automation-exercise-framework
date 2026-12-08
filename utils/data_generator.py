"""Generates synthetic users for registration. No real personal data is used.
E-mail addresses use the reserved example.com domain plus a unique suffix."""
import random
import re
import time

from faker import Faker

_fake = Faker("en_IN")
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def _letters(text: str) -> str:
    return re.sub(r"[^A-Za-z]", "", text) or "Test"


def generate_user() -> dict:
    first = _letters(_fake.first_name())
    last = _letters(_fake.last_name())
    suffix = f"{int(time.time() * 1000)}{random.randint(10, 99)}"
    return {
        "title": random.choice(["Mr", "Mrs"]),
        "name": f"{first} {last}",
        "first_name": first,
        "last_name": last,
        "email": f"{first}.{last}.{suffix}@example.com".lower(),
        "password": f"Qa@{random.randint(100000, 999999)}x",
        "birth_day": str(random.randint(1, 28)),
        "birth_month": random.choice(MONTHS),
        "birth_year": str(random.randint(1970, 2000)),
        "company": f"{last} Testing",
        "address": f"{random.randint(1, 99)} {_letters(_fake.last_name())} Street",
        "address2": f"Near {_letters(_fake.city())}",
        "country": "India",
        "state": _letters(_fake.state()),
        "city": _letters(_fake.city()),
        "zipcode": str(random.randint(110001, 800000)),
        "mobile": "9" + "".join(str(random.randint(0, 9)) for _ in range(9)),
    }
