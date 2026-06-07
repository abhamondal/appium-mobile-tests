from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class ProductsPage(BasePage):
    PRODUCTS_TITLE   = (AppiumBy.XPATH, '//*[@text="Products"]')
    PRODUCT_ITEM     = (AppiumBy.XPATH, '//*[@content-desc="store item"]')
    PRODUCT_NAME     = (AppiumBy.XPATH, '//*[@content-desc="store item text"]')
    PRODUCT_PRICE    = (AppiumBy.XPATH, '//*[@content-desc="store item price"]')
    ADD_TO_CART_BTN  = (AppiumBy.ACCESSIBILITY_ID, "Add To Cart button")
    CART_BADGE       = (AppiumBy.ACCESSIBILITY_ID, "cart badge")
    SORT_BUTTON      = (AppiumBy.ACCESSIBILITY_ID, "sort button")

    def is_products_screen_visible(self) -> bool:
        return self.is_visible(self.PRODUCTS_TITLE)

    def get_product_count(self) -> int:
        return len(self.find_all(self.PRODUCT_ITEM))

    def get_first_product_name(self) -> str:
        products = self.find_all(self.PRODUCT_NAME)
        return products[0].text if products else ""

    def add_first_product_to_cart(self):
        buttons = self.find_all(self.ADD_TO_CART_BTN)
        if buttons:
            buttons[0].click()

    def get_cart_badge_count(self) -> str:
        return self.get_text(self.CART_BADGE)

    def is_cart_badge_visible(self) -> bool:
        return self.is_visible(self.CART_BADGE)

    def tap_sort(self):
        self.click(self.SORT_BUTTON)
