"""Flow 2 - product search and product details (TC-08, TC-09, TC-10)."""
import pytest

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
    unrelated = [n for n in names if case["term"].lower() not in n.lower()]
    assert not unrelated, f"Results not matching '{case['term']}': {unrelated}"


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
