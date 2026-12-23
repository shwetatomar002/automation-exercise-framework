from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductDetailPage(BasePage):
    NAME = (By.CSS_SELECTOR, ".product-information h2")
    PRICE = (By.CSS_SELECTOR, ".product-information span span")
    AVAILABILITY = (By.XPATH, "//div[contains(@class,'product-information')]//p[contains(., 'Availability')]")

    CATEGORY = (By.XPATH, "//div[contains(@class,'product-information')]//p[contains(., 'Category')]")

    def open_url(self, url: str):
        self.driver.get(url)
        self.remove_ads()
        self.wait_visible(self.NAME)
        return self

    def category(self) -> str:
        return self.get_text(self.CATEGORY)

    def is_loaded(self) -> bool:
        return "/product_details/" in self.current_url and self.is_visible(self.NAME)

    def name(self) -> str:
        return self.get_text(self.NAME)

    def price(self) -> str:
        return self.get_text(self.PRICE)

    def availability(self) -> str:
        return self.get_text(self.AVAILABILITY)
