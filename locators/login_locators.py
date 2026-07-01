from selenium.webdriver.common.by import By

class LoginLocators:
    LOGIN_BUTTON = (By.XPATH, "//button[.//span[text()='Patient Login']]")
    PHONE_INPUT = (By.ID, "phoneNumber")
    SUBMIT_BTN = (By.XPATH, "//button[@type='submit']")
    OTP_INPUT = (By.XPATH, "//input[contains(@id,'otp')]")
    VERIFY_BTN = (By.XPATH, "//button[normalize-space()='Verify']")
    EMAIL_INPUT = (
        By.ID,
        "email"
    )

    PASSWORD_INPUT = (
        By.ID,
        "password"
    )

    LOGIN_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Login']"
    )