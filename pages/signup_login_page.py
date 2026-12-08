from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class SignupLoginPage(BasePage):
    # login form
    LOGIN_EMAIL = (By.CSS_SELECTOR, "input[data-qa='login-email']")
    LOGIN_PASSWORD = (By.CSS_SELECTOR, "input[data-qa='login-password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[data-qa='login-button']")
    LOGIN_ERROR = (By.CSS_SELECTOR, "form[action='/login'] p")
    # signup form (first step)
    SIGNUP_NAME = (By.CSS_SELECTOR, "input[data-qa='signup-name']")
    SIGNUP_EMAIL = (By.CSS_SELECTOR, "input[data-qa='signup-email']")
    SIGNUP_BUTTON = (By.CSS_SELECTOR, "button[data-qa='signup-button']")
    SIGNUP_ERROR = (By.CSS_SELECTOR, "form[action='/signup'] p")

    def open(self, path: str = "/login"):
        super().open(path)
        self.wait_visible(self.LOGIN_EMAIL)
        return self

    def is_loaded(self) -> bool:
        return self.is_visible(self.LOGIN_EMAIL) and self.is_visible(self.SIGNUP_EMAIL)

    # ---- login ----
    def attempt_login(self, email: str, password: str):
        """Submits the login form and stays on this page object (used for negative cases)."""
        self.log.info("Login attempt for %s", email)
        self.type_text(self.LOGIN_EMAIL, email)
        self.type_text(self.LOGIN_PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
        return self

    def login(self, email: str, password: str):
        """Valid login: waits for the logged-in indicator and returns the home page."""
        from pages.home_page import HomePage
        self.attempt_login(email, password)
        self.wait_visible(self.LOGGED_IN_AS)
        return HomePage(self.driver)

    def get_login_error(self) -> str:
        return self.text_if_visible(self.LOGIN_ERROR)

    # ---- signup ----
    def attempt_signup(self, name: str, email: str):
        """Submits the first signup step and stays on this page (used for negative cases)."""
        self.log.info("Signup attempt for %s", email)
        self.type_text(self.SIGNUP_NAME, name)
        self.type_text(self.SIGNUP_EMAIL, email)
        self.click(self.SIGNUP_BUTTON)
        return self

    def start_signup(self, name: str, email: str):
        """Valid first step: returns the account-information form."""
        self.attempt_signup(name, email)
        form = SignupFormPage(self.driver)
        form.wait_visible(SignupFormPage.PASSWORD)
        return form

    def get_signup_error(self) -> str:
        return self.text_if_visible(self.SIGNUP_ERROR)

    def submit_signup_empty(self) -> str:
        """Clicks Signup with empty fields; returns the browser's validation message."""
        self.click(self.SIGNUP_BUTTON)
        field = self.find(self.SIGNUP_NAME)
        return self.driver.execute_script("return arguments[0].validationMessage;", field)


class SignupFormPage(BasePage):
    """Second signup step: 'Enter Account Information'."""
    TITLE_MR = (By.ID, "id_gender1")
    TITLE_MRS = (By.ID, "id_gender2")
    PASSWORD = (By.CSS_SELECTOR, "input[data-qa='password']")
    DAYS = (By.CSS_SELECTOR, "select[data-qa='days']")
    MONTHS = (By.CSS_SELECTOR, "select[data-qa='months']")
    YEARS = (By.CSS_SELECTOR, "select[data-qa='years']")
    FIRST_NAME = (By.CSS_SELECTOR, "input[data-qa='first_name']")
    LAST_NAME = (By.CSS_SELECTOR, "input[data-qa='last_name']")
    COMPANY = (By.CSS_SELECTOR, "input[data-qa='company']")
    ADDRESS = (By.CSS_SELECTOR, "input[data-qa='address']")
    ADDRESS2 = (By.CSS_SELECTOR, "input[data-qa='address2']")
    COUNTRY = (By.CSS_SELECTOR, "select[data-qa='country']")
    STATE = (By.CSS_SELECTOR, "input[data-qa='state']")
    CITY = (By.CSS_SELECTOR, "input[data-qa='city']")
    ZIPCODE = (By.CSS_SELECTOR, "input[data-qa='zipcode']")
    MOBILE = (By.CSS_SELECTOR, "input[data-qa='mobile_number']")
    CREATE_ACCOUNT = (By.CSS_SELECTOR, "button[data-qa='create-account']")

    def register(self, user: dict):
        """Fills every mandatory field from the user dict and submits."""
        from pages.account_page import AccountPage
        self.click(self.TITLE_MR if user["title"] == "Mr" else self.TITLE_MRS)
        self.type_text(self.PASSWORD, user["password"])
        self.select_by_text(self.DAYS, user["birth_day"])
        self.select_by_text(self.MONTHS, user["birth_month"])
        self.select_by_text(self.YEARS, user["birth_year"])
        self.type_text(self.FIRST_NAME, user["first_name"])
        self.type_text(self.LAST_NAME, user["last_name"])
        self.type_text(self.COMPANY, user["company"])
        self.type_text(self.ADDRESS, user["address"])
        self.type_text(self.ADDRESS2, user["address2"])
        self.select_by_text(self.COUNTRY, user["country"])
        self.type_text(self.STATE, user["state"])
        self.type_text(self.CITY, user["city"])
        self.type_text(self.ZIPCODE, user["zipcode"])
        self.type_text(self.MOBILE, user["mobile"])
        self.click(self.CREATE_ACCOUNT)
        return AccountPage(self.driver)
