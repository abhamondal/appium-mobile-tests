import pytest
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from appium.webdriver.common.appiumby import AppiumBy


class TestCart:
    @pytest.fixture(autouse=True)
    def setup(self, logged_in_driver):
        self.driver = logged_in_driver
        self.products = ProductsPage(logged_in_driver)
        self.cart = CartPage(logged_in_driver)

    def _go_to_cart(self):
        self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, "cart badge").click()

    def test_cart_is_visible_after_navigation(self):
        self.products.add_first_product_to_cart()
        self._go_to_cart()
        assert self.cart.is_cart_visible()

    def test_cart_contains_added_product(self):
        self.products.add_first_product_to_cart()
        self._go_to_cart()
        assert self.cart.get_cart_item_count() == 1

    def test_cart_item_has_a_name(self):
        self.products.add_first_product_to_cart()
        self._go_to_cart()
        assert self.cart.get_first_item_name() != ""

    def test_removing_item_empties_cart(self):
        self.products.add_first_product_to_cart()
        self._go_to_cart()
        self.cart.remove_first_item()
        assert self.cart.get_cart_item_count() == 0

    def test_checkout_button_is_visible_with_items(self):
        self.products.add_first_product_to_cart()
        self._go_to_cart()
        assert self.cart.is_visible(self.cart.CHECKOUT_BUTTON)
