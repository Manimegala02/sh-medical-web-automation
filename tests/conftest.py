import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from utils.screenshot import take_screenshot
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

@pytest.fixture
def config():
    return {
        "base_url_email": "https://saiwellstaging.web.app/patient/login",
        "email": "vmanimegala325@gmail.com",
        "password": "22222222"
    }


@pytest.fixture
def driver():

    options = webdriver.ChromeOptions()

    options.set_capability(
        "goog:loggingPrefs",
        {"performance": "ALL"}
    )

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()

    yield driver

    driver.quit()


@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 30)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:
            take_screenshot(
                driver,
                f"{item.name}_FAILED"
            )