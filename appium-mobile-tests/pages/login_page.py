from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class LoginPage(BasePage):
    # Locators
    USERNAME_INPUT  = (AppiumBy.ACCESSIBILITY_ID, "Username input field")
    PASSWORD_INPUT  = (AppiumBy.ACCESSIBILITY_ID, "Password input field")
    LOGIN_BUTTON    = (AppiumBy.ACCESSIBILITY_ID, "Login button")
    ERROR_MESSAGE   = (AppiumBy.XPATH, '//*[@content-desc="generic-error-message"]')
    LOGIN_TITLE     = (AppiumBy.XPATH, '//*[@text="Login"]')

    def enter_username(self, username: str):
        self.type_text(self.USERNAME_INPUT, username)

    def enter_password(self, password: str):
        self.type_text(self.PASSWORD_INPUT, password)

    def tap_login(self):
        self.click(self.LOGIN_BUTTON)

    def login(self, username: str, password: str):
        self.enter_username(username)
        self.enter_password(password)
        self.tap_login()

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    def is_login_screen_visible(self) -> bool:
        return self.is_visible(self.LOGIN_TITLE)
