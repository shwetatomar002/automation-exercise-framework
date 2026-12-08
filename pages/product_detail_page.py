from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductDetailPage(BasePage):
    NAME = (By.CSS_SELECTOR, ".product-information h2")
    PRICE = (By.CSS_SELECTOR, ".product-information span span")
    AVAILABILITY = (By.XPATH, "//div[contains(@class,'product-information')]//p[contains(., 'Availability')]")

    def is_loaded(self) -> bool:
        return "/product_details/" in self.current_url and self.is_visible(self.NAME)

    def name(self) -> str:
        return self.get_text(self.NAME)

    def price(self) -> str:
        return self.get_text(self.PRICE)

    def availability(self) -> str:
        return self.get_text(self.AVAILABILITY)
