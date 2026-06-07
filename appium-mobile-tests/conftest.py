import pytest
import json
import os
from utils.driver_factory import get_driver
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def test_data():
    fixtures_path = os.path.join(os.path.dirname(__file__), "fixtures", "test_data.json")
    with open(fixtures_path) as f:
        return json.load(f)


@pytest.fixture(scope="function")
def driver():
    platform = os.getenv("PLATFORM", "android")
    d = get_driver(platform)
    yield d
    d.quit()


@pytest.fixture(scope="function")
def logged_in_driver(driver, test_data):
    login = LoginPage(driver)
    login.login(test_data["validUser"]["username"], test_data["validUser"]["password"])
    yield driver
