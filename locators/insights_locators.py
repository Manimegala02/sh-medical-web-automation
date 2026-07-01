from selenium.webdriver.common.by import By


class InsightsLocators:

    # Left Menu
    INSIGHTS_URL = "https://saiwellstaging.web.app/patient/insights"

    # Health Insights Banner
    HEALTH_INSIGHTS = (
        By.XPATH,
        "//span[normalize-space()='Insights']"
    )
    DEVICES_PAGE = (
        By.XPATH,
        "//span[normalize-space()='Devices']"
    )

    # Biologics Card
    BIOLOGICS_CARD = (
        By.XPATH,
        "//div[contains(text(),'Biologics')]"
    )
    Order_now_button = (
        By.XPATH,
        "//span[normalize-space()='Order Now']"
    )
    FILL_QUESTIONNAIRES_BUTTON = (
        By.XPATH,
        "//button[@class='ant-btn css-1x0dypw ant-btn-primary ant-btn-color-primary ant-btn-variant-solid ant-btn-sm ant-btn-block blue-btn']//span[contains(text(),'Fill Questionnaires')]"
    )
    QUESTIONNAIRE_ALREADY_SUBMITTED = (
       By.XPATH,
       "//*[contains(text(),'already been submitted')]"
    )
    # Question 1
    Q1_OPTION1 = (
       By.XPATH,
        "//div[@id='setOne_Q1']//span[text()='All of the time']"
    )
    Q1_OPTION2 = (
       By.XPATH,
       "//div[@id='setOne_Q1']//span[text()='Most of the time']"
    )
    Q1_OPTION3 = (
       By.XPATH,
       "//div[@id='setOne_Q1']//span[text()='Some of the time']"
    )
    Q1_OPTION4 = (
       By.XPATH,
       "//div[@id='setOne_Q1']//span[text()='A little of the time']"
    )
    
    Q1_OPTION5 = (
        By.XPATH,
        "//div[@id='setOne_Q1']//span[text()='None of the time']"
    )

    # Question 2
    Q2_OPTION1 = (
        By.XPATH,
        "//div[@id='setOne_Q2']//span[text()='More than Once a day']"
    )
    Q2_OPTION2 = (
        By.XPATH,
        "//div[@id='setOne_Q2']//span[text()='Once a day']"
    )
    Q2_OPTION3 = (
        By.XPATH,
        "//div[@id='setOne_Q2']//span[text()='3 to 6 times a week']"
    )
    Q2_OPTION4 = (
        By.XPATH,
        "//div[@id='setOne_Q2']//span[text()='Once or twice a week']"
    )
    Q2_OPTION5 = (
        By.XPATH,
        "//div[@id='setOne_Q2']//span[text()='Not at all']"
    )

    # Question 3
    Q3_OPTION1 = (
        By.XPATH,
        "//div[@id='setOne_Q3']//span[text()='4 or more nights a week']"
    )
    Q3_OPTION2 = (
        By.XPATH,
        "//div[@id='setOne_Q3']//span[text()='2 to 3 nights a week']"
    )
    Q3_OPTION3 = (
        By.XPATH,
        "//div[@id='setOne_Q3']//span[text()='Once a week']"
    )
    Q3_OPTION4 = (
        By.XPATH,
        "//div[@id='setOne_Q3']//span[text()='Once or twice']"
    )
    Q3_OPTION5 = (
        By.XPATH,
        "//div[@id='setOne_Q3']//span[text()='Not at all']"
    )

    # Question 4
    Q4_OPTION1 = (
        By.XPATH,
        "//div[@id='setOne_Q4']//span[text()='3 or more times per day']"
    )
    Q4_OPTION2 = (
        By.XPATH,
        "//div[@id='setOne_Q4']//span[text()='1 to 2 times per day']"
    )
    Q4_OPTION3 = (
        By.XPATH,
        "//div[@id='setOne_Q4']//span[text()='2 or 3 times per week']"
    )
    Q4_OPTION4 = (
        By.XPATH,
        "//div[@id='setOne_Q4']//span[text()='Once a week or less']"
    )
    Q4_OPTION5 = (
        By.XPATH,
        "//div[@id='setOne_Q4']//span[text()='Not at all']"
    )

    # Question 5
    Q5_OPTION1 = (
        By.XPATH,
        "//div[@id='setOne_Q5']//span[text()='Not Controlled at All']"
    )
    Q5_OPTION2 = (
        By.XPATH,
        "//div[@id='setOne_Q5']//span[text()='Poorly Controlled']"
    )
    Q5_OPTION3 = (
        By.XPATH,
        "//div[@id='setOne_Q5']//span[text()='Somewhat Controlled']"
    )
    Q5_OPTION4 = (
        By.XPATH,
        "//div[@id='setOne_Q5']//span[text()='Well Controlled']"
    )
    Q5_OPTION5 = (
        By.XPATH,
        "//div[@id='setOne_Q5']//span[text()='Completely Controlled']"
    )

    SUBMIT_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Submit']"
    )

    # Vitalogy Card
    VITALOGY_CARD = (
        By.XPATH,
        "//div[contains(text(),'Vitalogy')]"
    )

    # Surgery Card
    SURGERY_CARD = (
        By.XPATH,
        "//div[contains(text(),'SH Surgery')]"
    )
    
    BOOK_NOW_BUTTON = (
        By.XPATH,
        "//button[contains(.,'Book Now')]"
    )

    EDIT_DATES_BUTTON = (
        By.XPATH,
        "//button[contains(.,'Edit Dates')]"
    )
    SCHEDULE_SURGERY_MODAL = (
        By.XPATH,
        "//div[contains(text(),'Schedule Your Surgery')]"
    )

    PREFERRED_DATE_1 = (
        By.XPATH,
        "(//input[contains(@placeholder,'Select date')])[1]"
    )

    PREFERRED_DATE_2 = (
        By.XPATH,
        "(//input[contains(@placeholder,'Select date')])[2]"
    )

    PREFERRED_DATE_3 = (
        By.XPATH,
        "(//input[contains(@placeholder,'Select date')])[3]"
    )

    SUBMIT_DATES_BUTTON = (
        By.XPATH,
        "//button[contains(.,'Submit')]"
    )

    POST_OP_INSTRUCTIONS_BUTTON = (
        By.XPATH,
        "//button[contains(.,'Post-Op Instructions')]"
    )

    SURGERY_CHECKLIST_BUTTON = (
        By.XPATH,
        "//button[contains(.,'Surgery Checklist')]"
    )

    # Allergy Drops Card
    ALLERGY_DROPS_CARD = (
        By.XPATH,
        "//div[contains(text(),'Allergy Drops')]"
    )
    ORDER_VIALS =(By.XPATH, "//span[normalize-space()='Order Vials']")
    Close_Main  = (By.XPATH, "//button[@aria-label='Close']")
    LOG_SYM = (By.XPATH, "//span[normalize-space()='Log Symptoms']")
    LOG_DISCRIPTION = (By.XPATH, "//textarea[@id='SFOTO-SLIT-symptoms_description']")
    SYMPTOMS_REQUIRED_ERROR = (
        By.XPATH,
        "//div[contains(text(),'Description cannot be empty')]"
    )
    CLOSE_POPUP = (
        By.XPATH,
        "//button[@aria-label='Close']"
    )
    LOG_SUBMIT = (By.XPATH, "//button[@type='submit']")
    ALLERGY_FILLQ = (By.XPATH, "//button[contains(@class,'yellow-btn')]//span[text()='Fill Questionnaires']")
    Q1_Yes = (By.XPATH, "//div[@id='setOne_Q1']//span[text()='Yes']")
    Q1_No = (By.XPATH, "//div[@id='setOne_Q1']//span[text()='No']")
    Q2_Yes = (By.XPATH, "//div[@id='setOne_Q2']//span[text()='Yes']")
    Q2_No = (By.XPATH, "//div[@id='setOne_Q2']//span[text()='No']")
    Q3_Yes = (By.XPATH, "//div[@id='setOne_Q3']//span[text()='Yes']")
    Q3_No = (By.XPATH, "//div[@id='setOne_Q3']//span[text()='No']")
    Q4_Yes = (By.XPATH, "//div[@id='setOne_Q4']//span[text()='Yes']")
    Q4_No = (By.XPATH, "//div[@id='setOne_Q4']//span[text()='No']")
    # VIAL_DROPDOWN = (
    #     By.XPATH,
    #     "//div[@class='ant-select-selector'][.//span[contains(text(),'Vials Given')]]"
    # )

    # DROP_DROPDOWN = (
    #     By.XPATH,
    #     "//span[contains(text(),'No. of Drops Taken')]/ancestor::div[contains(@class,'ant-select')]"
    # )
    VIAL_DROPDOWN = (
        By.XPATH,
        "(//div[contains(@class,'ant-select-selector')])[1]"
    )
    DROP_DROPDOWN = (
        By.XPATH,
        "(//div[contains(@class,'ant-select-selector')])[2]"
    )

    Vial_A = (By.XPATH, "//div[contains(@class,'ant-select-item-option-content') and text()='Vial A']")
    Vial_B = (By.XPATH, "//div[contains(@class,'ant-select-item-option-content') and text()='Vial B']")
    Drop_1 = (By.XPATH,"//div[contains(@class,'ant-select-item-option-content') and text()='1']")
    Drop_2 = (By.XPATH,"//div[contains(@class,'ant-select-item-option-content') and text()='2']")
    Drop_3 = (By.XPATH,"//div[contains(@class,'ant-select-item-option-content') and text()='3']")
    Drop_4 = (By.XPATH,"//div[contains(@class,'ant-select-item-option-content') and text()='4']")
    Drop_5 = (By.XPATH,"//div[contains(@class,'ant-select-item-option-content') and text()='5']")
    Drop_6 = (By.XPATH,"//div[contains(@class,'ant-select-item-option-content') and text()='6']")
    Reaction = (By.XPATH, "//textarea[@id='setOne_Q6_0_reaction']")
    More_Update = (By.XPATH, "//span[normalize-space()='More Vial Updates']")
    Delete_X = (By.XPATH, "//div[contains(@class,'grey-fill')]//span[@title='Delete this row']")
    Submit_form = (By.XPATH, "//button[normalize-space()='Submit']")

    # Wellness Card
    WELLNESS_CARD = (
        By.XPATH,
        "//div[contains(text(),'Wellness')]"
    )

    # Sleep Therapy Booking Section
    SLEEP_BOOKING_SECTION = (
        By.XPATH,
        "//div[contains(text(),'Sleep Therapy Bookings')]"
    )
    # Speech Language Pathology Card
    SPEECH_LANGUAGE_PATHOLOGY_CARD = (
        By.XPATH,
        "//div[@id='SpeechLanguagePathology']"
    )

    # Instructions button
    SPEECH_LANGUAGE_PATHOLOGY_INSTRUCTIONS_BTN = (
        By.XPATH,
        "//div[@id='SpeechLanguagePathology']//button[.//span[contains(text(),'Instructions')] or contains(.,'Instructions')]"
    )
    DAILY_EXERCISE_REPORT_SUBMITTED = (
        By.XPATH,
        "//*[contains(text(),'Daily Exercise Report Submitted')]"
    )


    VOICE_QUALITY_BEFORE_EXERCISE = (
        By.XPATH,
        "//div[contains(text(),'Voice Quality Rating Before Exercises')]"
    )

    CONTINUE_BUTTON = (
        By.XPATH,
        "//button[.//span[normalize-space()='Continue']]"
    )

    MARK_COMPLETE_BUTTON = (
        By.XPATH,
        "//button[.//span[contains(text(),'Mark Complete')]]"
    )

    SUBMIT_DAILY_EXERCISE_REPORT = (
        By.XPATH,
        "//button[contains(.,'Submit Daily Exercise Report')]"
    )

    VOICE_QUALITY_AFTER_EXERCISE = (
        By.XPATH,
        "//div[contains(text(),'Voice Quality Rating After Exercises')]"
    )

    NEXT_BUTTON = (
        By.XPATH,
        "//button[.//span[normalize-space()='Next']]"
    )
    EFFORT_RATING_POPUP = (
        By.XPATH,
        "//div[contains(text(),'Effort Rating')]"
    )

    FINISH_AND_SUBMIT_BUTTON = (
        By.XPATH,
        "//button[contains(.,'Finish & Submit')]"
    )
    HEALTH_CARD = (
        By.XPATH,
        "//*[normalize-space()='Health']"
    )

    WEATHER_CARD = (
        By.XPATH,
        "//*[normalize-space()='Weather']"
    )

    SLEEP_THERAPY_BOOKINGS_CARD = (
        By.XPATH,
        "//*[contains(text(),'Sleep Therapy Bookings')]"
    )

    # # Appointment Date
    # APPOINTMENT_DATE = (
    #     By.XPATH,
    #     "//td[contains(text(),'/')]"
    # )

    # Booking ID
    # BOOKING_ID = (
    #     By.XPATH,
    #     "//*[contains(text(),'SF-')]"
    # )
    BOOKING_ID = (
        By.XPATH,
        "//div[normalize-space()='Booking ID']/following-sibling::div[1]"
    )

    # Location
    LOCATION = (
        By.XPATH,
        "//*[contains(text(),'sfoto')]"
    )

    # Time
    APPOINTMENT_TIME = (
        By.XPATH,
        "//*[contains(text(),'AM') or contains(text(),'PM')]"
    )
    APPOINTMENT_DATE = (
       By.XPATH,
        "//div[contains(text(),'Sleep Therapy Bookings')]"
        "/following::td[contains(text(),'06/')][1]"
    )