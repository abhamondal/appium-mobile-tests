from appium import webdriver
from appium.options import AppiumOptions
from utils.capabilities import ANDROID_CAPS, IOS_CAPS, APPIUM_SERVER


def get_android_driver():
    options = AppiumOptions()
    options.load_capabilities(ANDROID_CAPS)
    return webdriver.Remote(APPIUM_SERVER, options=options)


def get_ios_driver():
    options = AppiumOptions()
    options.load_capabilities(IOS_CAPS)
    return webdriver.Remote(APPIUM_SERVER, options=options)


def get_driver(platform: str = "android"):
    if platform.lower() == "android":
        return get_android_driver()
    elif platform.lower() == "ios":
        return get_ios_driver()
    else:
        raise ValueError(f"Unsupported platform: {platform}")
