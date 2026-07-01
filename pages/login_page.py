from pages.base_page import BasePage
from locators.login_locators import LoginLocators
from selenium.webdriver.support import expected_conditions as EC
class LoginPage(BasePage):

    def open_login(self, url):
     self.open(url)

    # def login(self, phone, otp):
    #     self.click(LoginLocators.LOGIN_BUTTON)
    #     self.type(LoginLocators.PHONE_INPUT, phone)
    #     self.click(LoginLocators.SUBMIT_BTN)
    #     self.type(LoginLocators.OTP_INPUT, otp)
    #     self.click(LoginLocators.VERIFY_BTN)

    #     # wait for navigation
    #     self.wait.until(EC.url_contains("/patient/insights"))
    def login(self, email, password):
        self.click(LoginLocators.LOGIN_BUTTON)
        self.type(LoginLocators.EMAIL_INPUT, email)
        self.type(LoginLocators.PASSWORD_INPUT, password)
        self.click(LoginLocators.LOGIN_BUTTON)
        self.wait.until(EC.url_contains("/patient/insights"))

        # ✅ IMPORTANT: return current URL
        return self.driver.current_url