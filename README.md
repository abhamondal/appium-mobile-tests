# Appium Mobile Test Automation — My Demo App

Mobile test automation for the [Sauce Labs My Demo App](https://github.com/saucelabs/my-demo-app-android) Android application using Appium and Python. Tests cover login, product listing, cart management and gesture interactions across Android and iOS.

![Appium](https://img.shields.io/badge/Appium-3.x-663399?logo=appium&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Android](https://img.shields.io/badge/Android-UiAutomator2-3DDC84?logo=android&logoColor=white)
![CI](https://github.com/abhamondal/appium-mobile-tests/actions/workflows/appium.yml/badge.svg)

---

## What is tested

| Module | Scenarios |
|---|---|
| Login | Valid login, invalid credentials, locked user, empty fields |
| Products | Screen visibility, product list, add to cart, scroll behaviour |
| Cart | Item added, item name, remove item, checkout button visibility |

**Total: 17 test cases · Android + iOS support**

---

## Project structure

```
appium-mobile-tests/
├── .github/workflows/    CI pipeline (Android emulator on Ubuntu)
├── tests/
│   ├── test_login.py     Login flow tests
│   ├── test_products.py  Product listing and cart badge
│   └── test_cart.py      Cart management tests
├── pages/
│   ├── base_page.py      Shared Appium helpers (wait, swipe, screenshot)
│   ├── login_page.py     Login screen locators and actions
│   ├── products_page.py  Products screen locators and actions
│   └── cart_page.py      Cart screen locators and actions
├── utils/
│   ├── capabilities.py   Android and iOS desired capabilities
│   └── driver_factory.py Appium RemoteWebDriver setup
├── fixtures/
│   └── test_data.json    Test user credentials
└── conftest.py           Shared pytest fixtures
```

---

## Getting started

**Prerequisites**
- Appium Server 3.x — `npm install -g appium`
- UiAutomator2 driver — `appium driver install uiautomator2`
- Android Studio with an emulator, or a real device connected via ADB
- Python 3.11+

**Setup**

```bash
git clone https://github.com/abhamondal/appium-mobile-tests.git
cd appium-mobile-tests

# Install Python dependencies
pip install -r requirements.txt

# Download the demo APK and place it in app/
mkdir app
# Download from: https://github.com/saucelabs/my-demo-app-android/releases
# Save as: app/MyDemoAppAndroid.apk

# Start Appium server
appium

# Run tests (in a new terminal)
pytest
```

**Run on iOS**

```bash
PLATFORM=ios pytest
```

---

## Key features

**Page Object Model** — each screen has its own class with locators and interaction methods, keeping tests clean and easy to maintain.

**Cross-platform ready** — capabilities are defined separately for Android (UiAutomator2) and iOS (XCUITest). Switch with the `PLATFORM` env variable.

**Gesture support** — `BasePage` includes `scroll_down()` and `scroll_up()` using native Appium swipe for realistic user interaction testing.

**Screenshot on failure** — tests capture screenshots automatically on failure via `take_screenshot()` in BasePage.

**CI with Android emulator** — GitHub Actions pipeline spins up an Android emulator, downloads the APK, starts Appium and runs the full suite automatically.

---

## Author

**Abha Singh** — QA Test Lead  
[linkedin.com/in/abha10](https://linkedin.com/in/abha10) · [github.com/abhamondal](https://github.com/abhamondal)
