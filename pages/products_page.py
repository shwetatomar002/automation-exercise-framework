from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class ProductsPage(BasePage):
    SEARCH_INPUT = (By.ID, "search_product")
    SEARCH_BUTTON = (By.ID, "submit_search")
    HEADING = (By.CSS_SELECTOR, "h2.title.text-center")
    PRODUCT_CARDS = (By.CSS_SELECTOR, ".features_items .product-image-wrapper")
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".features_items .productinfo p")
    VIEW_PRODUCT_LINKS = (By.CSS_SELECTOR, ".features_items a[href^='/product_details/']")

    def open(self, path: str = "/products"):
        super().open(path)
        self.wait_visible(self.SEARCH_INPUT)
        return self

    def search(self, term: str):
        self.log.info("Search for '%s'", term)
        self.type_text(self.SEARCH_INPUT, term)
        self.click(self.SEARCH_BUTTON)
        # wait until the page heading switches to the search-result heading
        WebDriverWait(self.driver, self.timeout).until(
            lambda d: "searched products" in self.text_if_visible(self.HEADING, 1).lower())
        return self

    def heading_text(self) -> str:
        return self.text_if_visible(self.HEADING)

    def is_search_heading_visible(self) -> bool:
        return "searched products" in self.heading_text().lower()

    def result_names(self) -> list:
        return [e.text.strip() for e in self.find_all(self.PRODUCT_NAMES) if e.text.strip()]

    def result_count(self) -> int:
        return len(self.result_names())

    def result_links(self) -> list:
        return [e.get_attribute("href") for e in self.find_all(self.VIEW_PRODUCT_LINKS)]

    def open_product(self, index: int = 0):
        from pages.product_detail_page import ProductDetailPage
        links = self.find_all(self.VIEW_PRODUCT_LINKS)
        if index >= len(links):
            raise IndexError(f"Only {len(links)} products listed, index {index} requested")
        self.click_element(links[index], description=f"View Product #{index}")
        detail = ProductDetailPage(self.driver)
        detail.wait_visible(ProductDetailPage.NAME)
        return detail
