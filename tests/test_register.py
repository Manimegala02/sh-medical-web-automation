from pages.register_page import RegisterPage
from locators.register_locators import RegisterLocators


def test_register(driver):

    register = RegisterPage(driver)
    register.open_register_page()

    register.register_patient()
    register.wait_for_url(RegisterLocators.INSIGHTS_URL)