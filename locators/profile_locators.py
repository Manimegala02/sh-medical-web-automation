from selenium.webdriver.common.by import By
class ProfileLocators:

    INSIGHTS_URL = "https://saiwellstaging.web.app/patient/insights"
    PROFILE_ICON = (By.XPATH, "//span[normalize-space()='Profile']")
    EDIT_BASIC_DETAILS = (
        By.XPATH,
        "//span[text()='Basic Details']/ancestor::div[contains(@class,'ant-collapse-item')]//button[.//span[text()='Edit']]"
    )
    FIRST_NAME = (By.XPATH,"//input[@id='firstName']")
    LAST_NAME = (By.XPATH,"//input[@id='lastName']")
    EMAIL = (By.XPATH,"//input[@id='email']")
    HFEET = (By.XPATH, "//input[@id='feet']")
    HINCHES = (By.XPATH, "//input[@id='inches']")
    WEIGHT_INPUT = (By.XPATH, "//input[@id='lbsWeight']")
    UPDATE = (By.XPATH, "//button[normalize-space()='Update']")
    CLOSE_BUTTON = (By.XPATH, "//span[@aria-label='close-circle']") #//*[name()='svg' and @data-icon='close-circle']
    TSTEPS = (By.XPATH, "//input[@id='targetSteps']")
    TCAL = (By.XPATH, "//input[@id='targetCalories']")
    SLEEP_START_TIME_INPUT = (By.XPATH, "//input[@id='targetSleepStartTime']")
    SLEEP_END_TIME_INPUT = (By.XPATH, "//input[@id='targetSleepEndTime']")
 
    # Ant Design time-picker dropdown panel + "OK" / "Now" buttons
    TIME_PANEL_OK_BTN = (By.XPATH, "//button[contains(@class,'ant-picker-ok')]//span[text()='OK']/..")
    TIME_PANEL_NOW_BTN = (By.XPATH, "//a[contains(@class,'ant-picker-now-btn')]")
 
    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit' or contains(.,'Save') or contains(.,'Submit')]")
    HEALTH_EDIT_DETAILS = (By.XPATH, "//span[text()='Health Stats']/ancestor::div[contains(@class,'ant-collapse-item')]//button[.//span[text()='Edit']]") 
    LOCATION_EDIT_DETAILS = (By.XPATH, "//span[text()='Location Details']/ancestor::div[contains(@class,'ant-collapse-item')]//button[.//span[text()='Edit']]")
    CLOSE_HEALTH = (By.XPATH, "//span[@id='3-close']")
    ADDRESS_LINE1 = (By.XPATH, "//input[@id='addressLine1']")
    CITY = (By.ID, "city")
    STATE = (By.ID, "state")
    ZIP = (By.ID, "zipcode")
    INSURENCE = (By.XPATH, "//span[text()='Insurance Details']/ancestor::div[contains(@class,'ant-collapse-item')]//button[.//span[text()='Edit']]")
    DROP_INSURENCE = (
        By.XPATH,
        "//label[contains(text(),'Primary Insurance')]/ancestor::div[contains(@class,'ant-form-item')]//div[contains(@class,'ant-select-selector')]"
    )
    DROP_INSOPTION = (
        By.XPATH,
        "//div[@class='ant-select-item-option-content'][normalize-space()='AETNA HILL PHYSICIANS HMO']"
    )
    PAYMENT_DETAILS_EDIT = (By.XPATH, "//span[text()='Payment Details']/following::button[1]")