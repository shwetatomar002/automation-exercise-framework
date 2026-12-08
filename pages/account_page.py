from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AccountPage(BasePage):
    """Account-created and account-deleted confirmation views."""
    CREATED_HEADER = (By.CSS_SELECTOR, "h2[data-qa='account-created']")
    DELETED_HEADER = (By.CSS_SELECTOR, "h2[data-qa='account-deleted']")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "a[data-qa='continue-button']")

    def is_account_created(self) -> bool:
        return self.is_visible(self.CREATED_HEADER, timeout=self.timeout)

    def is_account_deleted(self) -> bool:
        return self.is_visible(self.DELETED_HEADER, timeout=self.timeout)

    def continue_to_home(self):
        from pages.home_page import HomePage
        self.click(self.CONTINUE_BUTTON)
        self.wait_visible(self.LOGGED_IN_AS)
        return HomePage(self.driver)
