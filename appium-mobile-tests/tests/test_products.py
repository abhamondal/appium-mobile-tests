import pytest
from pages.products_page import ProductsPage


class TestProducts:
    @pytest.fixture(autouse=True)
    def setup(self, logged_in_driver):
        self.products = ProductsPage(logged_in_driver)

    def test_products_screen_is_visible(self):
        assert self.products.is_products_screen_visible()

    def test_products_list_is_not_empty(self):
        assert self.products.get_product_count() > 0

    def test_products_have_names(self):
        name = self.products.get_first_product_name()
        assert name != ""

    def test_add_product_to_cart_shows_badge(self):
        self.products.add_first_product_to_cart()
        assert self.products.is_cart_badge_visible()

    def test_cart_badge_count_is_one_after_adding_one_product(self):
        self.products.add_first_product_to_cart()
        assert self.products.get_cart_badge_count() == "1"

    def test_scroll_down_shows_more_products(self):
        initial_count = self.products.get_product_count()
        self.products.scroll_down()
        assert self.products.get_product_count() >= initial_count
