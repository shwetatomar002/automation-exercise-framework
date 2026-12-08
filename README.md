# Selenium Test Automation Framework for Automation Exercise

UI test automation framework for https://automationexercise.com built with Selenium WebDriver, Python and Pytest,
using the Page Object Model. This is the code for **Weeks 1 to 8** of the dissertation plan
(set-up, core framework, Flow 1 and the start of Flow 2).

## Setup
```bash
python -m venv venv
venv\Scripts\activate          # Windows      (Linux/macOS: source venv/bin/activate)
pip install -r requirements.txt
```
Chrome and/or Firefox must be installed. Selenium Manager downloads the matching driver automatically.

## Run
```bash
pytest -m unit                          # offline helper checks, no browser
pytest -m smoke                         # critical scenarios only
pytest                                  # everything
pytest -m flow1 --browser firefox       # Flow 1 on Firefox
pytest -m smoke --headless              # no browser window
pytest tests/test_login_logout.py -k tc02
```
Outputs: logs in `logs/`, failure screenshots in `reports/screenshots/`.
(The HTML report is added in Week 13.)

## Structure
```
config/config.ini         base URL, default browser, timeouts
conftest.py               --browser/--headless options, driver fixture, failure screenshot, registered_user fixture
pages/base_page.py        click/type/wait/scroll, advert removal, shared header actions
pages/home_page.py, signup_login_page.py, account_page.py, products_page.py, product_detail_page.py
utils/driver_factory.py   Chrome/Firefox creation
utils/data_generator.py   synthetic users (Faker)
utils/json_reader.py, logger.py, config.py, account_cleanup.py
data/users.json, products.json
tests/test_registration.py, test_login_logout.py, test_product_search.py, unit/
docs/test_cases.md        manual test cases and traceability matrix
```

## Weeks covered
| Week | Deliverable | Where |
|---|---|---|
| 1-2 | Set-up, repository, folder structure | whole repo, requirements.txt, pytest.ini |
| 3 | Manual test cases, locators | docs/test_cases.md, locators inside page classes |
| 4 | BasePage, driver factory, conftest, config, logging | base_page.py, driver_factory.py, conftest.py, config/, logger.py |
| 5 | Home and Signup/Login pages, registration | signup_login_page.py, test_registration.py |
| 6 | Login, logout, negative login, account page | test_login_logout.py, account_page.py |
| 7 | Faker generator, JSON reader, data-driven Flow 1 | data_generator.py, users.json |
| 8 | Products and Product Detail pages, product search | products_page.py, test_product_search.py |

## First-run checklist (important)
The code was written from the dissertation outline and the site's public structure. **Run it yourself and verify:**
1. `pytest -m unit` passes.
2. Open each page in the browser's developer tools and confirm the locators (CSS selectors in each page class).
3. Confirm the exact messages in `data/users.json` match what the site shows.
4. Confirm the search results for "Top" and "Jeans" contain those words (TC-08), or change the terms in `data/products.json`.
5. Check that the site's **Delete Account** link works after registration (used for clean-up); if not, note accounts left behind as a limitation.
6. Record Python, Selenium, Pytest, browser and driver versions (the browser version is written to the log on every test).
7. Do not run the full suite repeatedly in a short time. Be considerate of the public site.
