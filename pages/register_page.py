# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# from pages.base_page import BasePage
# from locators.register_locators import RegisterLocators
# from utils.logger import log_based_on_input
# from utils.screenshot import take_screenshot


# class RegisterPage(BasePage):

#     def open_register_page(self):

#         log_based_on_input(
#             sentence="Opening Registration Page"
#         )

#         self.driver.get(
#             RegisterLocators.BASE_URL
#         )

#         WebDriverWait(self.driver, 20).until(
#             EC.visibility_of_element_located(
#                 RegisterLocators.PATIENT_LOGIN
#             )
#         )

#     # ---------------------------
#     # Navigation
#     # ---------------------------

#     def click_patient_login(self):

#         self.click(
#             RegisterLocators.PATIENT_LOGIN
#         )

#     def click_register_here(self):

#         self.click(
#             RegisterLocators.REGISTER
#         )

#     # ---------------------------
#     # Step 1 - Phone
#     # ---------------------------

#     def enter_phone(self, phone):

#         self.send_keys(
#             RegisterLocators.PHONE,
#             phone
#         )

#     def submit_phone(self):

#         self.click(
#             RegisterLocators.REG_BUTTON
#         )

#     def get_phone_blank_error(self):

#         return self.get_text(
#             RegisterLocators.PHONE_BLANK_ERROR
#         )

#     # ---------------------------
#     # Step 2 - OTP
#     # ---------------------------

#     def enter_otp(self, otp):

#         self.send_keys(
#             RegisterLocators.OTP,
#             otp
#         )

#     def submit_otp(self):

#         self.click(
#             RegisterLocators.REG_BUTTON
#         )

#     def is_invalid_otp_displayed(self):

#         return self.is_element_visible(
#             RegisterLocators.INVALID_OTP_ERROR
#         )

#     # ---------------------------
#     # Step 3 - Registration
#     # ---------------------------

#     def fill_registration_form(
#         self,
#         first_name,
#         last_name,
#         email,
#         password,
#         confirm_password,
#         dob
#     ):

#         self.send_keys(
#             RegisterLocators.FIRST_NAME,
#             first_name
#         )

#         self.send_keys(
#             RegisterLocators.LAST_NAME,
#             last_name
#         )

#         self.send_keys(
#             RegisterLocators.EMAIL,
#             email
#         )

#         self.send_keys(
#             RegisterLocators.PASSWORD,
#             password
#         )

#         self.send_keys(
#             RegisterLocators.CONFIRM_PASSWORD,
#             confirm_password
#         )

#         self.send_keys(
#             RegisterLocators.DOB,
#             dob
#         )

#         gender_dropdown = WebDriverWait(
#             self.driver,
#             20
#         ).until(
#             EC.element_to_be_clickable(
#                 RegisterLocators.GENDER_DROPDOWN
#             )
#         )

#         gender_dropdown.click()

#         self.click(
#             RegisterLocators.FEMALE
#         )

#     def accept_terms(self):

#         self.click(
#             RegisterLocators.CHECKBOX
#         )

#     def submit_registration(self):

#         take_screenshot(
#             self.driver,
#             "Registration_Page"
#         )

#         self.click(
#             RegisterLocators.REG_BUTTON
#         )

#     # ---------------------------
#     # Complete Positive Flow
#     # ---------------------------

#     def register_patient(self):

#         log_based_on_input(
#             sentence="Starting Registration Flow"
#         )

#         self.click_patient_login()

#         self.click_register_here()

#         self.enter_phone(
#             "5454545454"
#         )

#         self.submit_phone()

#         self.enter_otp(
#             "111111"
#         )

#         self.submit_otp()

#         self.fill_registration_form(
#             first_name="Manimegala",
#             last_name="V",
#             email="vmanimegala325@gmail.com",
#             password="22222222",
#             confirm_password="22222222",
#             dob="02/27/2002"
#         )

#         self.accept_terms()

#         self.submit_registration()

#         log_based_on_input(
#             sentence="Registration Completed"
#         )

#     # ---------------------------
#     # Negative Flows
#     # ---------------------------

#     def submit_blank_phone(self):

#         self.click_patient_login()

#         self.click_register_here()

#         self.submit_phone()

#     def submit_invalid_otp(self):

#         self.click_patient_login()

#         self.click_register_here()

#         self.enter_phone(
#             "5454545454"
#         )

#         self.submit_phone()

#         self.enter_otp(
#             "999999"
#         )

#         self.submit_otp()

#     def submit_password_mismatch(self):

#         self.click_patient_login()

#         self.click_register_here()

#         self.enter_phone(
#             "5454545454"
#         )

#         self.submit_phone()

#         self.enter_otp(
#             "111111"
#         )

#         self.submit_otp()

#         self.fill_registration_form(
#             first_name="Manimegala",
#             last_name="V",
#             email="vmanimegala325@gmail.com",
#             password="22222222",
#             confirm_password="33333333",
#             dob="02/27/2002"
#         )

#         self.accept_terms()

#         self.submit_registration()

#     def submit_invalid_dob(self):

#         self.click_patient_login()

#         self.click_register_here()

#         self.enter_phone(
#             "5454545454"
#         )

#         self.submit_phone()

#         self.enter_otp(
#             "111111"
#         )

#         self.submit_otp()

#         self.fill_registration_form(
#             first_name="Manimegala",
#             last_name="V",
#             email="vmanimegala325@gmail.com",
#             password="22222222",
#             confirm_password="22222222",
#             dob="27/02/2002"
#         )

#         self.accept_terms()

#         self.submit_registration()

from time import sleep

from pages.base_page import BasePage
from locators.register_locators import RegisterLocators
from utils.logger import log_based_on_input
from utils.screenshot import take_screenshot
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class RegisterPage(BasePage):
    def open_register_page(self):

     print("Opening URL...")
     self.driver.get(RegisterLocators.BASE_URL)

     print("Current URL:", self.driver.current_url)
     time.sleep(10)
    def register_patient(self):

        log_based_on_input(
            sentence="Starting Registration Flow"
        )

        self.click(RegisterLocators.PATIENT_LOGIN)

        self.click(RegisterLocators.REGISTER)

        self.send_keys(
            RegisterLocators.PHONE,
            "5454545454"
        )

        self.click(RegisterLocators.REG_BUTTON)

        self.send_keys(
            RegisterLocators.OTP,
            "111111"
        )

        self.click(RegisterLocators.REG_BUTTON)

        self.send_keys(
            RegisterLocators.FIRST_NAME,
            "Manimegala"
        )

        self.send_keys(
            RegisterLocators.LAST_NAME,
            "V"
        )

        self.send_keys(
            RegisterLocators.EMAIL,
            "vmanimegala325@gmail.com"
        )

        self.send_keys(
            RegisterLocators.PASSWORD,
            "22222222"
        )

        self.send_keys(
            RegisterLocators.CONFIRM_PASSWORD,
            "22222222"
        )

        self.send_keys(
            RegisterLocators.DOB,
            "02/27/2002"
        )

        # self.click(RegisterLocators.GENDER_DROPDOWN)
        G_dropdown = WebDriverWait(self.driver, 20).until(
             EC.element_to_be_clickable(RegisterLocators.GENDER_DROPDOWN)
        )

        G_dropdown.click()

        self.click(RegisterLocators.FEMALE)

        self.click(RegisterLocators.CHECKBOX)

        take_screenshot(
            self.driver,
            "Registration_Page"
        )

        self.click(RegisterLocators.REG_BUTTON)

        log_based_on_input(
            sentence="Registration Completed"
        )