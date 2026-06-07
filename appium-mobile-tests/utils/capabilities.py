import os

# Download the demo APK from:
# https://github.com/saucelabs/my-demo-app-android/releases
# Place it in the project root as: app/MyDemoAppAndroid.apk

ANDROID_CAPS = {
    "platformName": "Android",
    "appium:deviceName": os.getenv("DEVICE_NAME", "Android Emulator"),
    "appium:platformVersion": os.getenv("PLATFORM_VERSION", "13.0"),
    "appium:app": os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "app", "MyDemoAppAndroid.apk")
    ),
    "appium:automationName": "UiAutomator2",
    "appium:autoGrantPermissions": True,
    "appium:newCommandTimeout": 60,
    "appium:noReset": False,
}

IOS_CAPS = {
    "platformName": "iOS",
    "appium:deviceName": os.getenv("IOS_DEVICE_NAME", "iPhone 14"),
    "appium:platformVersion": os.getenv("IOS_PLATFORM_VERSION", "16.0"),
    "appium:app": os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "app", "MyDemoApp.app")
    ),
    "appium:automationName": "XCUITest",
    "appium:autoAcceptAlerts": True,
    "appium:newCommandTimeout": 60,
    "appium:noReset": False,
}

APPIUM_SERVER = os.getenv("APPIUM_SERVER", "http://127.0.0.1:4723")
