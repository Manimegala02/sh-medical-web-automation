import logging
from pages.login_page import LoginPage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def test_login_flow(driver, config):

    login = LoginPage(driver)

    login.open_login(config["base_url_email"])

    current_url = login.login(
        config["email"],
        config["password"]
    )

    driver.save_screenshot("login_success.png")

    assert "/patient/insights" in current_url

    logger.info("✅ User logged in successfully")

    # login.open(config["base_url"])
    # login.login(config["phone"], config["otp"])
    