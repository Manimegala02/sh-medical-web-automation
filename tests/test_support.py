from pages.login_page import LoginPage
from pages.support_page import SupportPage
from locators.support_locators import SupportLocators



def test_support_flow(driver, config):

    login = LoginPage(driver)
    support = SupportPage(driver)
    # login.open_login(config["base_url"])
    # login.login(config["phone"], config["otp"])
    login.open_login(config["base_url_email"])
    login.login(config["email"], config["password"])
    support.support_page()
    support.open_troubleshoot()    
    support.open_blood_pressure_issue()
    support.open_thermometer_issue()
    support.open_technical()
    support.open_clinic()


    # support.complete_support_flow()