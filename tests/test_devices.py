from pages.login_page import LoginPage
from pages.devices_page import DevicesPage


def test_devices_flow(driver, config):
    login = LoginPage(driver)
    devices = DevicesPage(driver)

    # login.open_login(config["base_url"])
    # login.login(config["phone"], config["otp"])
    login.open_login(config["base_url_email"])
    login.login(config["email"], config["password"])

    devices.go_to_devices()
    devices.allergy_biologics()
    devices.pre_post_procedure()
    devices.visals()