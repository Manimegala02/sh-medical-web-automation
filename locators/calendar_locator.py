from selenium.webdriver.common.by import By


class CalendarLocators:

    # Login
    PATIENT_LOGIN = (
        By.XPATH,
        "https://saiwellstaging.web.app/patient/login"
    )

    EMAIL = (
        By.ID,
        "email"
    )

    PASSWORD = (
        By.ID,
        "password"
    )

    LOGIN_BTN = (
        By.XPATH,
        "//button[@type='submit']"
    )

    # Programs
    PROGRAMS_TAB = (By.XPATH, "//span[normalize-space()='Programs']")

    EXPLORE_NOW = (
        By.XPATH,
        "//div[normalize-space()='SH Sleep & Snoring']"
        "/following::button[.//span[normalize-space()='Explore Now']][1]"
    )

    FOTONA_PROGRAM = (
        By.XPATH,
        "//div[text()='Fotona NightLase']"
        "/ancestor::div[contains(@class,'ant-card')]//button"
    )

    LOCATION_DROPDOWN = (
        By.XPATH,
        "//label[text()='Location']"
            "/following::div[contains(@class,'ant-select-selector')][1]"
        # "//div[contains(@class,'ant-modal')]"
        # "//div[text()='Fotona NightLase']"
        # "/ancestor::div[contains(@class,'ant-card')]"
        # "//button"
    )

    LOCATION_OPTION = (
        By.XPATH,
        "//div[@class='ant-select-item-option-content']"
    )

    NEXT_BTN = (
        By.XPATH,
        "//button[@type='submit']"
    )

    # Calendar
    CURRENT_MONTH = (
        By.XPATH,
        "//div[contains(@class,'calendar')]//*[contains(text(),'2026')]"
    )

    NEXT_MONTH_BTN = (
        By.XPATH,
        "(//button[@type='button'])[2]"
    )

    PREVIOUS_MONTH_BTN = (
        By.XPATH,
        "(//button[@type='button'])[1]"
    )

    AUG_14 = (
        By.XPATH,
        "//td[@title='2026-08-14']"
    )