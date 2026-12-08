from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class HomePage(BasePage):
    def open(self, path: str = "/"):
        super().open(path)
        self.wait.until(EC.title_contains("Automation Exercise"))
        return self

    def is_loaded(self) -> bool:
        return "Automation Exercise" in self.driver.title
