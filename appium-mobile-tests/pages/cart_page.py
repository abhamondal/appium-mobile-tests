from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class CartPage(BasePage):
    CART_TITLE       = (AppiumBy.XPATH, '//*[@text="My Cart"]')
    CART_ITEM        = (AppiumBy.XPATH, '//*[@content-desc="cart item"]')
    CART_ITEM_NAME   = (AppiumBy.XPATH, '//*[@content-desc="cart item title"]')
    REMOVE_BUTTON    = (AppiumBy.ACCESSIBILITY_ID, "remove item")
    CHECKOUT_BUTTON  = (AppiumBy.ACCESSIBILITY_ID, "Proceed To Checkout button")
    EMPTY_CART_MSG   = (AppiumBy.XPATH, '//*[@text="No Items"]')

    def is_cart_visible(self) -> bool:
        return self.is_visible(self.CART_TITLE)

    def get_cart_item_count(self) -> int:
        try:
            return len(self.find_all(self.CART_ITEM))
        except Exception:
            return 0

    def get_first_item_name(self) -> str:
        items = self.find_all(self.CART_ITEM_NAME)
        return items[0].text if items else ""

    def remove_first_item(self):
        buttons = self.find_all(self.REMOVE_BUTTON)
        if buttons:
            buttons[0].click()

    def tap_checkout(self):
        self.click(self.CHECKOUT_BUTTON)

    def is_cart_empty(self) -> bool:
        return self.is_visible(self.EMPTY_CART_MSG)
