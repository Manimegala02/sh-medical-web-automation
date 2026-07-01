import pytest
from pages.register_page import RegisterPage
from locators.register_locators import RegisterLocators


class TestRegisterNegative:

    def test_blank_phone_number(self, driver):

        register = RegisterPage(driver)
        register.open_register_page()

        register.click(RegisterLocators.PATIENT_LOGIN)
        register.click(RegisterLocators.REGISTER)

        register.click(RegisterLocators.REG_BUTTON)

        assert register.is_element_visible(
            RegisterLocators.PHONE_BLANK_ERROR
        )

    def test_invalid_otp(self, driver):

        register = RegisterPage(driver)
        register.open_register_page()

        register.click(RegisterLocators.PATIENT_LOGIN)
        register.click(RegisterLocators.REGISTER)

        register.send_keys(
            RegisterLocators.PHONE,
            "5454545454"
        )

        register.click(RegisterLocators.REG_BUTTON)

        register.send_keys(
            RegisterLocators.OTP,
            "999999"
        )

        register.click(RegisterLocators.REG_BUTTON)

        assert register.is_element_visible(
            RegisterLocators.INVALID_OTP_ERROR
        )

    def test_blank_otp(self, driver):

        register = RegisterPage(driver)
        register.open_register_page()

        register.click(RegisterLocators.PATIENT_LOGIN)
        register.click(RegisterLocators.REGISTER)

        register.send_keys(
            RegisterLocators.PHONE,
            "5454545454"
        )

        register.click(RegisterLocators.REG_BUTTON)

        register.click(RegisterLocators.REG_BUTTON)

        assert register.is_element_visible(
            RegisterLocators.OTP_INPUT
        )

    def test_password_mismatch(self, driver):

        register = RegisterPage(driver)
        register.open_register_page()

        register.click(RegisterLocators.PATIENT_LOGIN)
        register.click(RegisterLocators.REGISTER)

        register.send_keys(
            RegisterLocators.PHONE,
            "5454545454"
        )

        register.click(RegisterLocators.REG_BUTTON)

        register.send_keys(
            RegisterLocators.OTP,
            "111111"
        )

        register.click(RegisterLocators.REG_BUTTON)

        register.send_keys(
            RegisterLocators.FIRST_NAME,
            "Manimegala"
        )

        register.send_keys(
            RegisterLocators.LAST_NAME,
            "V"
        )

        register.send_keys(
            RegisterLocators.EMAIL,
            "vmanimegala325@gmail.com"
        )

        register.send_keys(
            RegisterLocators.PASSWORD,
            "22222222"
        )

        register.send_keys(
            RegisterLocators.CONFIRM_PASSWORD,
            "33333333"
        )

        register.send_keys(
            RegisterLocators.DOB,
            "02/27/2002"
        )

        register.click(RegisterLocators.GENDER_DROPDOWN)
        register.click(RegisterLocators.FEMALE)
        register.click(RegisterLocators.CHECKBOX)

        register.click(RegisterLocators.REG_BUTTON)

        assert register.is_element_visible(
            RegisterLocators.PASSWORD_MISMATCH_ERROR
        )

    def test_invalid_email(self, driver):

        register = RegisterPage(driver)
        register.open_register_page()

        register.click(RegisterLocators.PATIENT_LOGIN)
        register.click(RegisterLocators.REGISTER)

        register.send_keys(
            RegisterLocators.PHONE,
            "5454545454"
        )

        register.click(RegisterLocators.REG_BUTTON)

        register.send_keys(
            RegisterLocators.OTP,
            "111111"
        )

        register.click(RegisterLocators.REG_BUTTON)

        register.send_keys(
            RegisterLocators.FIRST_NAME,
            "Manimegala"
        )

        register.send_keys(
            RegisterLocators.LAST_NAME,
            "V"
        )

        register.send_keys(
            RegisterLocators.EMAIL,
            "invalidemail"
        )

        register.send_keys(
            RegisterLocators.PASSWORD,
            "22222222"
        )

        register.send_keys(
            RegisterLocators.CONFIRM_PASSWORD,
            "22222222"
        )

        register.send_keys(
            RegisterLocators.DOB,
            "02/27/2002"
        )

        register.click(RegisterLocators.GENDER_DROPDOWN)
        register.click(RegisterLocators.FEMALE)
        register.click(RegisterLocators.CHECKBOX)

        register.click(RegisterLocators.REG_BUTTON)

        assert "@" not in driver.find_element(
            *RegisterLocators.EMAIL
        ).get_attribute("value")

    def test_invalid_dob_format(self, driver):

        register = RegisterPage(driver)
        register.open_register_page()

        register.click(RegisterLocators.PATIENT_LOGIN)
        register.click(RegisterLocators.REGISTER)

        register.send_keys(
            RegisterLocators.PHONE,
            "5454545454"
        )

        register.click(RegisterLocators.REG_BUTTON)

        register.send_keys(
            RegisterLocators.OTP,
            "111111"
        )

        register.click(RegisterLocators.REG_BUTTON)

        register.send_keys(
            RegisterLocators.FIRST_NAME,
            "Manimegala"
        )

        register.send_keys(
            RegisterLocators.LAST_NAME,
            "V"
        )

        register.send_keys(
            RegisterLocators.EMAIL,
            "vmanimegala325@gmail.com"
        )

        register.send_keys(
            RegisterLocators.PASSWORD,
            "22222222"
        )

        register.send_keys(
            RegisterLocators.CONFIRM_PASSWORD,
            "22222222"
        )

        register.send_keys(
            RegisterLocators.DOB,
            "27/02/2002"
        )

        register.click(RegisterLocators.GENDER_DROPDOWN)
        register.click(RegisterLocators.FEMALE)
        register.click(RegisterLocators.CHECKBOX)

        register.click(RegisterLocators.REG_BUTTON)

        assert register.is_element_visible(
            RegisterLocators.DOB_FORMAT_ERROR
        )

    def test_terms_checkbox_not_selected(self, driver):

        register = RegisterPage(driver)
        register.open_register_page()

        register.click(RegisterLocators.PATIENT_LOGIN)
        register.click(RegisterLocators.REGISTER)

        register.send_keys(
            RegisterLocators.PHONE,
            "5454545454"
        )

        register.click(RegisterLocators.REG_BUTTON)

        register.send_keys(
            RegisterLocators.OTP,
            "111111"
        )

        register.click(RegisterLocators.REG_BUTTON)

        register.send_keys(
            RegisterLocators.FIRST_NAME,
            "Manimegala"
        )

        register.send_keys(
            RegisterLocators.LAST_NAME,
            "V"
        )

        register.send_keys(
            RegisterLocators.EMAIL,
            "vmanimegala325@gmail.com"
        )

        register.send_keys(
            RegisterLocators.PASSWORD,
            "22222222"
        )

        register.send_keys(
            RegisterLocators.CONFIRM_PASSWORD,
            "22222222"
        )

        register.send_keys(
            RegisterLocators.DOB,
            "02/27/2002"
        )

        register.click(RegisterLocators.GENDER_DROPDOWN)
        register.click(RegisterLocators.FEMALE)

        # checkbox intentionally skipped

        register.click(RegisterLocators.REG_BUTTON)

        assert driver.current_url != RegisterLocators.INSIGHTS_URL