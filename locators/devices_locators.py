from selenium.webdriver.common.by import By


class DevicesLocators:

    DEVICES = (
        By.XPATH,
        "//span[text()='Devices']"
    )

    # ALLERGY_BIOLOGICS = (
    #     By.XPATH,
    #     "//button[@fdprocessedid='gkputk']//span[contains(text(),'Order Online')]"
    # )
    ALLERGY_BIOLOGICS = (
        By.XPATH,
        "//div[contains(., 'Allergy') and contains(., 'Biologics')]"
        "/parent::div/parent::div/parent::div/descendant::button"
    )

    PRE_POST_PROCEDURE = (
        By.XPATH,
        "//div[text()='Pre Post Procedure']/parent::div/parent::div/parent::div/descendant::button"
    )
    VISALS = (
        By.XPATH,
        "//div[text()='Vials Allergy(Drops)']/parent::div/parent::div/parent::div/descendant::button"
    )
    ORDER_VIALS_CLOSE_BUTTON = (
        By.XPATH,
        "//div[@class='ant-modal-content']//button[contains(@class,'ant-modal-close')]"
    )

    OK_BUTTON = (
        By.XPATH,
        "//button[@type='button' and text()='Ok']"
    )
    CHANGE_BUTTON = (
        By.XPATH,
        "//span[normalize-space()='Change']"
    )

    # TENOVI_BPM = (
    #     By.XPATH,
    #     "//div[@class='bold' and text()='Tenovi BPM - L']"
    # )

    # TENOVI_PULSE = (
    #     By.XPATH,
    #     "//div[@class='bold' and text()='Tenovi Pulse Ox']"
    # )

    # TENOVI_THERMOMETER = (
    #     By.XPATH,
    #     "//div[@class='bold' and text()='Tenovi Thermometer']"
    # )