"""BasePage: common actions and the site header, shared by every page object.

Rules followed here:
  * explicit, condition-based waits only (no time.sleep)
  * locators are (By, value) tuples stored as class constants
  * page objects return state or other page objects; assertions live in tests
"""
from selenium.common.exceptions import (ElementClickInterceptedException,
                                        StaleElementReferenceException, TimeoutException)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from utils import config
from utils.logger import get_logger

# Removes advertisement iframes and the consent pop-up that can cover elements.
_REMOVE_ADS_JS = """
const selectors = ["ins.adsbygoogle", "iframe[id^='aswift']", "iframe[id^='google_ads']",
                   "div[id^='google_ads']", "iframe[title='Advertisement']",
                   "#ad_position_box", ".fc-consent-root"];
let removed = 0;
selectors.forEach(s => document.querySelectorAll(s).forEach(e => { e.remove(); removed++; }));
document.body.style.overflow = "auto";
return removed;
"""


class BasePage:
    # ---- header locators (present on every page) ----
    SIGNUP_LOGIN_LINK = (By.CSS_SELECTOR, "header a[href='/login']")
    PRODUCTS_LINK = (By.CSS_SELECTOR, "header a[href='/products']")
    CART_LINK = (By.CSS_SELECTOR, "header a[href='/view_cart']")
    LOGOUT_LINK = (By.CSS_SELECTOR, "header a[href='/logout']")
    DELETE_ACCOUNT_LINK = (By.CSS_SELECTOR, "header a[href='/delete_account']")
    LOGGED_IN_AS = (By.XPATH, "//header//a[contains(normalize-space(.), 'Logged in as')]")

    def __init__(self, driver):
        self.driver = driver
        self.timeout = config.explicit_wait()
        self.wait = WebDriverWait(driver, self.timeout,
                                  ignored_exceptions=(StaleElementReferenceException,))
        self.log = get_logger(type(self).__name__)

    # ---- navigation ----
    def open(self, path: str = ""):
        url = config.base_url() + path
        self.log.info("Open %s", url)
        self.driver.get(url)
        self.remove_ads()
        return self

    @property
    def current_url(self) -> str:
        return self.driver.current_url

    def wait_url_contains(self, fragment: str) -> bool:
        try:
            return self.wait.until(EC.url_contains(fragment))
        except TimeoutException:
            return False

    # ---- element helpers ----
    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def is_visible(self, locator, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.click_element(element, description=str(locator))

    def click_element(self, element, description: str = "element"):
        self.scroll_to(element)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.log.warning("Click intercepted on %s: removing ads and retrying", description)
            self.remove_ads()
            try:
                element.click()
            except ElementClickInterceptedException:
                self.log.warning("Still intercepted on %s: using JavaScript click", description)
                self.driver.execute_script("arguments[0].click();", element)

    def type_text(self, locator, text: str, clear: bool = True):
        element = self.wait_visible(locator)
        if clear:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator) -> str:
        return self.wait_visible(locator).text.strip()

    def text_if_visible(self, locator, timeout: int = 5) -> str:
        """Text of the element, or an empty string if it does not appear."""
        return self.get_text(locator) if self.is_visible(locator, timeout) else ""

    def select_by_text(self, locator, text: str):
        Select(self.wait_visible(locator)).select_by_visible_text(text)

    def scroll_to(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    def remove_ads(self) -> int:
        removed = self.driver.execute_script(_REMOVE_ADS_JS)
        if removed:
            self.log.info("Removed %s advert/overlay element(s)", removed)
        return removed

    # ---- header actions shared by all pages ----
    def go_to_signup_login(self):
        from pages.signup_login_page import SignupLoginPage
        self.click(self.SIGNUP_LOGIN_LINK)
        page = SignupLoginPage(self.driver)
        page.wait_visible(SignupLoginPage.LOGIN_EMAIL)
        return page

    def go_to_products(self):
        from pages.products_page import ProductsPage
        self.click(self.PRODUCTS_LINK)
        return ProductsPage(self.driver)

    def logout(self):
        from pages.signup_login_page import SignupLoginPage
        self.click(self.LOGOUT_LINK)
        page = SignupLoginPage(self.driver)
        page.wait_visible(SignupLoginPage.LOGIN_EMAIL)
        return page

    def delete_account(self):
        from pages.account_page import AccountPage
        self.click(self.DELETE_ACCOUNT_LINK)
        return AccountPage(self.driver)

    def is_logged_in_as(self, name: str) -> bool:
        text = self.text_if_visible(self.LOGGED_IN_AS)
        return bool(text) and name.lower() in text.lower()

    def is_logged_in(self, timeout: int = 3) -> bool:
        return self.is_visible(self.LOGGED_IN_AS, timeout)
