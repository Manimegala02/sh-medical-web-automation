from locators.profile_locators import ProfileLocators
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
import time


def test_profile_flow(driver, config):
    login = LoginPage(driver)
    profile = ProfilePage(driver)

    # login.open_login(config["base_url"])
    # login.login(config["phone"], config["otp"])
    login.open_login(config["base_url_email"])
    login.login(config["email"], config["password"])

    time.sleep(5)

    profile.go_to_profile()

    # ---------------- Basic Details ---------------- #
    profile.edit_basic_details()

    # ---------------- Health Details ---------------- #
    profile.edit_health_details()

    # ---------------- Location Details ---------------- #
    profile.edit_location_details()

    # ---------------- Insurance Details ---------------- #
    profile.edit_insurance_details()

    # ---------------- Payment Details ---------------- #
    profile.edit_payment_details()








# from locators.profile_locators import ProfileLocators
# from pages.login_page import LoginPage
# from pages.profile_page import ProfilePage
# import time


# def test_profile_flow(driver, config):
#     login = LoginPage(driver)
#     programs = ProfilePage(driver)

#     # login.open_login(config["base_url"])
#     # login.login(config["phone"], config["otp"])
#     login.open_login(config["base_url_email"])
#     login.login(config["email"], config["password"])
    
#     time.sleep(5)
#     programs.go_to_profile()
#     programs.click_edit()
#     time.sleep(5)
    # programs.wait_for_url(ProfileLocators.INSIGHTS_URL)