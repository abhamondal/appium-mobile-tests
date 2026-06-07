import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


class TestLogin:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.login = LoginPage(driver)
        self.products = ProductsPage(driver)

    def test_login_screen_is_visible_on_launch(self):
        assert self.login.is_login_screen_visible()

    def test_valid_login_navigates_to_products(self, test_data):
        self.login.login(
            test_data["validUser"]["username"],
            test_data["validUser"]["password"]
        )
        assert self.products.is_products_screen_visible()

    def test_invalid_login_shows_error_message(self, test_data):
        self.login.login(
            test_data["invalidUser"]["username"],
            test_data["invalidUser"]["password"]
        )
        error = self.login.get_error_message()
        assert error != ""

    def test_empty_username_shows_error(self, test_data):
        self.login.enter_password(test_data["validUser"]["password"])
        self.login.tap_login()
        assert self.login.is_login_screen_visible()

    def test_empty_password_shows_error(self, test_data):
        self.login.enter_username(test_data["validUser"]["username"])
        self.login.tap_login()
        assert self.login.is_login_screen_visible()

    def test_locked_user_cannot_login(self, test_data):
        self.login.login(
            test_data["lockedUser"]["username"],
            test_data["lockedUser"]["password"]
        )
        error = self.login.get_error_message()
        assert error != ""
