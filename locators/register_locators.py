from selenium.webdriver.common.by import By


class RegisterLocators:

    BASE_URL = "https://saiwellstaging.web.app/"

    PATIENT_LOGIN = (
        By.XPATH,
        "//button[.//span[text()='Patient Login']]"
    )

    REGISTER = (
        By.XPATH,
        "//span[normalize-space()='Register Here']"
    )

    PHONE = (
        By.ID,
        "phoneNumber"
    )
    REG_BUTTON = (
        By.XPATH,
        "//button[@type='submit']"
    )

    OTP = (
        By.ID,
        "otp"
    )

    FIRST_NAME = (
        By.ID,
        "firstName"
    )

    LAST_NAME = (
        By.ID,
        "lastName"
    )

    EMAIL = (
        By.ID,
        "email"
    )

    PASSWORD = (
        By.ID,
        "password"
    )

    CONFIRM_PASSWORD = (
        By.ID,
        "confirmPassword"
    )

    DOB = (
        By.ID,
        "dateOfBirth"
    )
    GENDER_DROPDOWN = (
        By.XPATH,
        "//div[contains(@class,'ant-select-selector')]"
    )

    FEMALE = (
        By.XPATH,
      "//div[@title='Female']"
    ) 


    CHECKBOX = (
        By.XPATH,
        "//input[@type='checkbox']"
    )

    SUBMIT = (
        By.XPATH,
        "//button[@type='submit']"
    )
    INSIGHTS_URL = "https://saiwellstaging.web.app/patient/insights"
      # ---------- Step 1: Phone number ----------
    PHONE_BLANK_ERROR = (By.XPATH, "//span[normalize-space()='Phone Number cannot be blank']")
    COUNTRY_CODE_US = (By.XPATH, "//span[@title='+1']")
    COUNTRY_CODE_IN = (By.XPATH, "//span[@title='+91']")
    # Not explicitly given in source locators; update to the real id/name if different.
    PHONE_INPUT = (By.XPATH, "//input[@id='phoneNumber' or @name='phoneNumber']")
    SUBMIT_BTN = (By.XPATH, "//button[@type='submit']")

    # ---------- Step 2: OTP ----------
    OTP_INPUT = (By.XPATH, "//input[@id='otp']")
    GENERIC_ERROR = (By.XPATH, "//span[normalize-space()='Someting went wrong. Try again.']")
    INVALID_OTP_ERROR = (By.XPATH, "//span[normalize-space()='Invalid Passcode']")
    RESEND_CODE_LINK = (By.XPATH, "//a[normalize-space()='Resend Code']")
    VERIFY_BTN = (By.XPATH, "//button[normalize-space()='Verify']")

    # ---------- Step 3: Registration form ----------
    FIRST_NAME_INPUT = (By.XPATH, "//input[@id='firstName']")
    LAST_NAME_INPUT = (By.XPATH, "//input[@id='lastName']")
    EMAIL_INPUT = (By.XPATH, "//input[@id='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@id='password']")
    CONFIRM_PASSWORD_INPUT = (By.XPATH, "//input[@id='confirmPassword']")
    DOB_INPUT = (By.XPATH, "//input[@id='dateOfBirth']")
    DOB_FORMAT_ERROR = (By.XPATH, "//div[contains(text(),'Must be in MM/DD/YYYY format')]")
    TERMS_CHECKBOX = (By.XPATH, "//span[@class='ant-checkbox-inner']")
    PASSWORD_MISMATCH_ERROR = (By.XPATH, "//div[contains(text(),'Both password should be same')]")
    # Same submit-type button is reused on the registration step.
    REGISTER_SUBMIT_BTN = (By.XPATH, "//button[@type='submit']")