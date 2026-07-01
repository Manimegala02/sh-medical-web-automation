from selenium.webdriver.common.by import By


class SupportLocators:
    SUPPORT = (
        By.XPATH,   
        " //a[@title='Support']"
    )

    TROUBLESHOOT = (
        By.XPATH,
        "//div[contains(text(),'Troubleshoot')]"
    )

    TECHNICAL = (
        By.XPATH,
        "//div[contains(text(),'Technical')]"
    )
    ISSURES = (
        By.XPATH,
        "//input[@id='issue']"  
    )
    DISCRIPTION = (
        By.XPATH,   
        "//textarea[@id='description']"
    )
    SUBMIT = (
        By.XPATH,
        "//button[@type='submit']"
    )

    EXPAND_TROUBLESHOOT = (
        By.XPATH,
        "//div[contains(text(),'Troubleshoot')]/following::*[name()='svg'][1]"
    )

    LED_ISSUE = (
        By.XPATH,
        "//span[contains(text(),'gateway LED')]"
    )

    BLOOD_PRESSURE = (
        By.XPATH,
        "//span[contains(text(),'blood pressure monitor')]"
    )

    THERMOMETER = (
        By.XPATH,
        "//span[contains(text(),'thermometer')]"
    )
    CLINIC = (
        By.XPATH,   
        "//a[@data-testid='clinic']//img[@alt='more']"
    )
    Dropdown = (
        By.XPATH,   
        "//label[contains(text(),'Clinic')]/following::div[contains(@class,'ant-select-selector')][1]"
    )
    Dropdown_Option = (
        By.XPATH,       
        "//div[contains(@class,'ant-select-item-option-content') and text()='SH Medical']"
    )