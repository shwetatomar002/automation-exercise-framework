"""Flow 2 - product search and product details (TC-08, TC-09, TC-10)."""
import pytest

from pages.product_detail_page import ProductDetailPage
from pages.products_page import ProductsPage
from utils.json_reader import load_json

DATA = load_json("products.json")
pytestmark = pytest.mark.flow2


@pytest.mark.smoke
@pytest.mark.parametrize("case", DATA["search_matching"], ids=lambda c: c["term"])
def test_tc08_search_with_matching_term(driver, case):
    page = ProductsPage(driver).open().search(case["term"])
    names = page.result_names()
    assert page.is_search_heading_visible(), "Search-result heading not shown"
    assert names, f"No products found for '{case['term']}'"
    links = page.result_links()
    assert len(links) == len(names), "Product names and links do not line up"
    term = case["term"].lower()
    to_check = [(n, link) for n, link in zip(names, links) if term not in n.lower()]
    detail = ProductDetailPage(driver)
    unrelated = [n for n, link in to_check
                 if term not in detail.open_url(link).category().lower()]
    assert not unrelated, f"Neither name nor category matches '{case['term']}': {unrelated}"


@pytest.mark.regression
def test_tc09_search_with_no_match(driver):
    page = ProductsPage(driver).open().search(DATA["search_no_match"])
    assert page.is_search_heading_visible()
    assert page.result_count() == 0, f"Unexpected results: {page.result_names()}"


@pytest.mark.regression
def test_tc10_view_product_details(driver):
    page = ProductsPage(driver).open()
    listed_name = page.result_names()[0]
    detail = page.open_product(0)
    assert detail.is_loaded()
    assert detail.name() == listed_name
    assert detail.price(), "Price should be displayed"
    assert "availability" in detail.availability().lower()
