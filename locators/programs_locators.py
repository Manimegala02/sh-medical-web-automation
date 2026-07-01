from selenium.webdriver.common.by import By


class ProgramsLocators:
    
    INSIGHTS_URL = "https://saiwellstaging.web.app/patient/insights"
    PROGRAMS_TAB = (By.XPATH, "//span[normalize-space()='Programs']")
    MORE_1 = (By.XPATH, "//p[contains(text(),'Our Allergists provide cutting-edge medical manage')]//a[normalize-space()='More']")
    CLOSE_1 = (By.XPATH, "//span[normalize-space()='Close']")
    EXPLORE_NOW = (By.XPATH, "(//button[.//span[normalize-space()='Explore Now']])[1]")

    # Program cards
    JOIN_BIOLOGICS = (
        By.XPATH,
        "//div[normalize-space()='Biologics']/ancestor::div[contains(@class,'ant-card')]//button[.//span[text()='Join Now']]"
    )

    JOIN_SLIT = (
        By.XPATH,
        "//div[contains(.,'Allergy Drops')]//button[.//span[text()='Join Now']]"
    )

    # Form fields
    MRN_INPUT = (By.ID, "mrn")

    PROVIDER_DROPDOWN = (
        By.XPATH,
        "//label[text()='Provider']/following::div[contains(@class,'ant-select-selector')][1]"
    )

    PROVIDER_OPTION = (
        By.XPATH,
        "//div[@class='ant-select-item-option-content'][normalize-space()='Provider Demo']"
    )

    # ✅ ADD THIS
    ADDRESS_LINE1 = (By.ID, "addressLine1")

    # Submit
    JOIN_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'ant-modal')]//button[normalize-space()='Join']"
    )
    MORE_2 = (By.XPATH, "//p[contains(text(),'Welcome to SH Surgery, where we specialize in prov')]//a[normalize-space()='More']") 
    SURGERY_MORE = (By.XPATH, "//div[text()='SH Surgery']/following::a[normalize-space()='Know More'][1]")
    DASHBOARD = (By.XPATH, "//span[normalize-space()='View Dashboard']")
    JOIN_NOW_SH_SURGERY = (
        By.XPATH,
        "//div[.//div[contains(text(),'SH Surgery')]]//button[.//span[text()='Join Now']]"
    )

    DATE1 = (By.ID, "preferredDate1")
    DATE2 = (By.ID, "preferredDate2")
    DATE3 = (By.ID, "preferredDate3")
    SURGERY_TYPE_INPUT = (
      By.XPATH,
      "//input[@id='surgeryType']/ancestor::div[contains(@class,'ant-select-selector')]"
    )
    SURGERY_OPTION = (By.XPATH, "//div[@title='Tonsillectomy']")

    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit']")
    WELLNESS_MORE = (By.XPATH, "//div[text()='SH Wellness']/following::a[normalize-space()='Know More'][1]")
    JOIN_NOW_WELLNESS = (
      By.XPATH,
     "//div[.//div[normalize-space()='SH Wellness']]//button[.//span[normalize-space()='Join Now']]"
    )
    JOIN_Wellness = (By.XPATH, "//button[normalize-space()='Join']")
    #SH Speech Language Pathology
    Speech_MORE = (By.XPATH, "//p[contains(text(),'The Voice and Swallowing department is an interdis')]//a[normalize-space()='More']") 
    Speech_KnowMORE = (By.XPATH, "(//a[normalize-space()='Know More'])[3]")
    DASHBOARD = (By.XPATH, "//span[normalize-space()='View Dashboard']")
    Speech_JOIN = (
        By.XPATH,
        "//div[contains(text(),'Voice, Upper Airway, and Swallowing')]/following::button[.//span[normalize-space()='Join Now']][1]"
    )
    Speech_Dropdown = (By.XPATH, "//input[@id='provider']/ancestor::div[contains(@class,'ant-select-selector')]")
    Speech_Option = (By.XPATH, "//div[@class='ant-select-item-option-content'][normalize-space()='Bharath Prachi']")
    SPEAKING_VOICE = (By.XPATH, "//input[@class='ant-checkbox-input' and @value='Speaking Voice']")
    SINGING_VOICE  = (By.XPATH, "//input[@class='ant-checkbox-input' and @value='Singing Voice']")
    BREATHING      = (By.XPATH, "//input[@class='ant-checkbox-input' and @value='Breathing']")
    COUGHING_THROAT_CLEARING = (By.XPATH, "//input[@class='ant-checkbox-input' and @value='Coughing or Throat Clearing']")
    SWALLOWING     = (By.XPATH, "//input[@class='ant-checkbox-input' and @value='Swallowing']")
    JOIN_Speech = (By.XPATH, "//button[normalize-space()='Join']")
    
    SH_AUDIOLOGY = (
      By.XPATH,
      "//div[normalize-space()='SH Audiology']/following::button[.//span[normalize-space()='Explore Now']][1]"
    )
    MORE_3 = (By.XPATH, "//p[contains(text(),'Hearing health providers offer state of the art he')]//a[normalize-space()='More']")
    JOIN_NOW_VITALOGY = (
        By.XPATH,
        "//div[contains(@class,'ant-modal')]//div[contains(.,'Vitalogy')]//button[.//span='Join Now']"
    )

    VITALOGY_JOIN = (By.XPATH, "//button[normalize-space()='Join']")
    VIT_EXPLORE = (By.XPATH, "//span[normalize-space()='Explore Now']")
    
    # LACE_AI_JOIN = (By.XPATH, "(//div[contains(@class,'ant-modal')]//span[normalize-space()='Join Now'])[2]")
    LACE_AI_JOIN = (
        By.XPATH,
        "//div[contains(@class,'ant-modal')]"
        "//div[.//div[normalize-space()='LACE AI Pro']]"
        "//button[.//span[normalize-space()='Join Now']]"
    )
    ENT_DROPDOWN = (By.XPATH, "//input[@id='entProviderName']/ancestor::div[contains(@class,'ant-select-selector')]")
    ENT_OPTION = (By.XPATH, "//div[@class='ant-select-item-option-content'][normalize-space()='Provider Demo']")
    AP_DROPDOWN = (By.XPATH, "//input[@id='audiologistProviderName']/ancestor::div[contains(@class,'ant-select-selector')]")
    AP_OPTION = (By.XPATH, "//span[contains(@title,'Provider Demo')]")
    CANAL = (By.XPATH, "//input[@value='Completely in the canal (CIC)']")
    ITC = (By.XPATH, "//input[@value='In the canal  (ITC)']")
    ITE = (By.XPATH, "//input[@value='In the ear (ITE)']")
    BTE = (By.XPATH, "//input[@value='Mini-BTE (open fit)']")
    SBTE = (By.XPATH, "//input[@value='Standard behind the ear (BTE)']")
    RIC = (By.XPATH, "//input[@value='Receiver in the canal (RIC)']")
    IMPLANT = (By.XPATH, "//input[@value='Cochlear implant']")
    NONE = (By.XPATH, "//input[@value='None']")
    SH_YES = (By.XPATH, "//input[@value='Yes']")
    SH_No = (By.XPATH, "//input[@value='No']")
    SH_OTHER = (By.XPATH, "//input[@value='I don’t wear hearing aids']")
    CPAY = (By.XPATH, "//button[@type='submit']")
    NEXT_BENT = (By.XPATH, "//button[contains(text(),'Next')]") 
    BACK = (By.XPATH, "//button[.//span[contains(@class,'arrow-left')]]")
    PAY_ENT=(By.XPATH, "//button[normalize-space()='Pay']") 
    FINALPAY = (By.XPATH, "//div[@class='SubmitButton-IconContainer']")
    MORE_4 = (By.XPATH, "//p[contains(text(),'Our Providers make testing, diagnosis and treatmen')]//a[normalize-space()='More']")
    SH_SLEEP_SNORING = (
        By.XPATH,
        "//div[normalize-space()='SH Sleep & Snoring']/following::button[.//span[normalize-space()='Explore Now']][1]"
    )
    HOME_SLEEP_BOOK = (
        By.XPATH,
        "//div[.//text()[contains(.,'Home Sleep Device')]]//button[.//span[text()='Book Now']]"
    )
    HEIGHT_FEET = (By.ID, "ring_feet")
    HEIGHT_INCHES = (By.ID, "ring_inches")
    WEIGHT_INPUT = (By.ID, "ring_lbsWeight")
    OPTION_HOME_SLEEP = (
        By.XPATH,
        "//div[@id='ring_QA1']//label[.//span[contains(text(),'home sleep test')]]"
    )
    OPTION_DIAGNOSED = (
        By.XPATH,
        "//div[@id='ring_QA1']//label[.//span[contains(text(),'already been diagnosed')]]"
    )
    OPTION_OTHER = (
        By.XPATH,
        "//div[@id='ring_QA1']//label[.//span[contains(text(),'Other')]]"
    )
    SNORE_YES = (
        By.XPATH,
        "//div[@id='ring_QB1']//label[.//span[normalize-space()='Yes']]"
    )
    SNORE_NO = (
        By.XPATH,
        "//div[@id='ring_QB1']//label[.//span[normalize-space()='No']]"
    )
     #     //div[@id='ring_QB1']//input[@type='radio' and @value='1']   # Yes
      # //div[@id='ring_QB1']//input[@type='radio' and @value='2']   # No
    CHOKINHG_YES = (
        By.XPATH,
        "//div[@id='ring_QB2']//label[.//span[normalize-space()='Yes']]"
    )
    CHOKING_NO = (
        By.XPATH,
        "//div[@id='ring_QB2']//label[.//span[normalize-space()='No']]"
    )
    BREATHING_YES = (
        By.XPATH,
        "//div[@id='ring_QB3']//label[.//span[normalize-space()='Yes']]"
    )
    BREATHING_NO = (
        By.XPATH,
        "//div[@id='ring_QB3']//label[.//span[normalize-space()='No']]"
    )
    TIRED_YES = (
        By.XPATH,
        "//div[@id='ring_QB4']//label[.//span[normalize-space()='Yes']]"
    )
    TIRED_NO = (
        By.XPATH,
        "//div[@id='ring_QB4']//label[.//span[normalize-space()='No']]"
    )
    REFRESH_YES = (
        By.XPATH,
        "//div[@id='ring_QB5']//label[.//span[normalize-space()='Yes']]"
    )   
    REFRESH_NO = (
        By.XPATH,
        "//div[@id='ring_QB5']//label[.//span[normalize-space()='No']]"
    )
    AWAKE_YES = (
        By.XPATH,
        "//div[@id='ring_QB6']//label[.//span[normalize-space()='Yes']]"
    )
    AWAKE_NO = (
        By.XPATH,
        "//div[@id='ring_QB6']//label[.//span[normalize-space()='No']]"
    )
    COMFORTABLE_YES = (
        By.XPATH,
        "//div[@id='ring_QB7']//label[.//span[normalize-space()='Yes']]"
    )
    COMFORTABLE_NO = (
        By.XPATH,
        "//div[@id='ring_QB7']//label[.//span[normalize-space()='No']]"
    )
    EPWORTH_NOCHANCE = (
        By.XPATH,
        "//div[@id='ring_QC1']//label[.//span[normalize-space()='No Chance']]"
    )
    EPWORTH_SLIGHT = (
        By.XPATH,
        "//div[@id='ring_QC1']//label[.//span[normalize-space()='Slight']]"
    )
    EPWORTH_MODERATE = (
        By.XPATH,
        "//div[@id='ring_QC1']//label[.//span[normalize-space()='Moderate']]"
    )
    EPWORTH_HIGH = (
        By.XPATH,
        "//div[@id='ring_QC1']//label[.//span[normalize-space()='High']]"
    )
    TV_NOCHANCE = (
        By.XPATH,
        "//div[@id='ring_QC2']//label[.//span[normalize-space()='No Chance']]"
    )
    TV_SLIGHT = (
        By.XPATH,
        "//div[@id='ring_QC2']//label[.//span[normalize-space()='Slight']]"
    )
    TV_MODERATE = (
        By.XPATH,
        "//div[@id='ring_QC2']//label[.//span[normalize-space()='Moderate']]"
    )
    TV_HIGH = (
        By.XPATH,
        "//div[@id='ring_QC2']//label[.//span[normalize-space()='High']]"
    )
    MEETING_NOCHANCE = (
        By.XPATH,
        "//div[@id='ring_QC3']//label[.//span[normalize-space()='No Chance']]"
    )
    MEETING_SLIGHT = (
        By.XPATH,
        "//div[@id='ring_QC3']//label[.//span[normalize-space()='Slight']]"
    )
    MEETING_MODERATE = (
        By.XPATH,
        "//div[@id='ring_QC3']//label[.//span[normalize-space()='Moderate']]"
    )
    MEETING_HIGH = (
        By.XPATH,
        "//div[@id='ring_QC3']//label[.//span[normalize-space()='High']]"
    )
    CAR_NOCHANCE = (
        By.XPATH,
        "//div[@id='ring_QC4']//label[.//span[normalize-space()='No Chance']]"
    )
    CAR_SLIGHT = (
        By.XPATH,
        "//div[@id='ring_QC4']//label[.//span[normalize-space()='Slight']]"
    )
    CAR_MODERATE = (
        By.XPATH,
        "//div[@id='ring_QC4']//label[.//span[normalize-space()='Moderate']]"
    )
    CAR_HIGH = (
        By.XPATH,
        "//div[@id='ring_QC4']//label[.//span[normalize-space()='High']]"
    )
    LYING_NOCHANCE = (
        By.XPATH,
        "//div[@id='ring_QC5']//label[.//span[normalize-space()='No Chance']]"
    )
    LYING_SLIGHT = (
        By.XPATH,
        "//div[@id='ring_QC5']//label[.//span[normalize-space()='Slight']]"
    )
    LYING_MODERATE = (
        By.XPATH,
        "//div[@id='ring_QC5']//label[.//span[normalize-space()='Moderate']]"
    )
    LYING_HIGH = (
        By.XPATH,
        "//div[@id='ring_QC5']//label[.//span[normalize-space()='High']]"
    )
    SITTING_NOCHANCE = (
        By.XPATH,
        "//div[@id='ring_QC6']//label[.//span[normalize-space()='No Chance']]"
    )
    SITTING_SLIGHT = (
        By.XPATH,
        "//div[@id='ring_QC6']//label[.//span[normalize-space()='Slight']]"
    )
    SITTING_MODERATE = (
        By.XPATH,
        "//div[@id='ring_QC6']//label[.//span[normalize-space()='Moderate']]"
    )
    SITTING_HIGH = (
        By.XPATH,
        "//div[@id='ring_QC6']//label[.//span[normalize-space()='High']]"
    )
    LUNCH_NOCHANCE = (
        By.XPATH,
        "//div[@id='ring_QC7']//label[.//span[normalize-space()='No Chance']]"
    )
    LUNCH_SLIGHT = (
        By.XPATH,
        "//div[@id='ring_QC7']//label[.//span[normalize-space()='Slight']]"
    )
    LUNCH_MODERATE = (
        By.XPATH,
        "//div[@id='ring_QC7']//label[.//span[normalize-space()='Moderate']]"
    )
    LUNCH_HIGH = (
        By.XPATH,
        "//div[@id='ring_QC7']//label[.//span[normalize-space()='High']]"
    )
    LIGHT_NOCHANCE = (
        By.XPATH,
        "//div[@id='ring_QC8']//label[.//span[normalize-space()='No Chance']]"
    )
    LIGHT_SLIGHT = (
        By.XPATH,
        "//div[@id='ring_QC8']//label[.//span[normalize-space()='Slight']]"
    )
    LIGHT_MODERATE = (
        By.XPATH,
        "//div[@id='ring_QC8']//label[.//span[normalize-space()='Moderate']]"
    )
    LIGHT_HIGH = (
        By.XPATH,
        "//div[@id='ring_QC8']//label[.//span[normalize-space()='High']]"
    )
    CPAP_YES = (
        By.XPATH,
        "//div[@id='ring_QD1']//label[.//span[normalize-space()='Yes']]"
    )
    SLIDER_VALUE_5 = (
       By.XPATH,
        "//div[@id='ring_QD1-SD1']//span[text()='5']"
    )
    
    DISAREA =(By.ID, "ring_QD1-SD2")
    CPAP_NO = (
        By.XPATH,
        "//div[@id='ring_QD1']//label[.//span[normalize-space()='No']]"
    )
    SUBMIT_SLEEPBOOK = (
        By.XPATH,
        "//button[normalize-space()='Submit']"
    )
    LOCATION_DROPDOWN = (By.XPATH, "//label[text()='Location']/following::div[contains(@class,'ant-select-selector')][1]")
    LOCATION_OPTION = (By.XPATH, "//div[contains(@class,'ant-select-item-option')]//div[text()='sfoto']")
    ORDERING_PROVIDER = (By.XPATH, "//label[contains(., 'Ordering Provider')]/following::div[contains(@class,'ant-select-selector')][1]")
    ORDERINGPROVIDER_OPTION = (By.XPATH, "//div[@class='ant-select-item-option-content'][normalize-space()='Dr. Lauren Luk']")
    PRIMARY_DROPDOWN = (By.XPATH, "//label[text()='Primary Insurance']/following::div[contains(@class,'ant-select-selector')][1]")
    PRIMARY_OPTION = (By.XPATH, "//div[@class='ant-select-item-option-content'][normalize-space()='AETNA BTMG']")
    SELF_PAY = (By.XPATH, "//input[@id='paymentStatus']")
    NEXT_BUTTON = (By.XPATH, "//button[normalize-space()='Next']")
    SLEEPSTUDY_DATE = (By.XPATH, "//td[contains(@class,'ant-picker-cell')]//div[text()='30']")
    TIME_SLOT = (By.XPATH, "//span[text()='12:30 PM']")
    GO_BACK = (By.XPATH, "//span[normalize-space()='Go Back']")
    NEXT_BTIME = (By.XPATH, "//button[@type='submit']")
    MOBILE_INPUT = (By.XPATH, "//input[@type='tel']")
    CARD = (By.XPATH, "//button[@aria-label='Pay with card']")
    CARDNO = (By.XPATH, "//input[@id='cardNumber']")
    CARDEXP = (By.NAME, "cardExpiry")
    CARDCVV = (By.NAME, "cardCvc")
    HOLDER_NAME = (By.XPATH, "//input[@id='billingName']")
    SAVEPAYMENT = (By.XPATH, "//div[@class='SubmitButton-IconContainer']")
    DONEBUTTON = (By.XPATH, "//button[normalize-space()='Done']")
    # FOTONA_BOOK = (
    #     By.XPATH,
    #     "//div[contains(@class,'ant-modal')]"
    #     "//div[text()='Fotona NightLase']"
    #     "/ancestor::div[contains(@class,'ant-card')]"
    #     "//button"
    # )
    FOTONA_BOOK = (By.XPATH, "//button[@name='fotonaBook']//span[contains(text(),'Book Now')]")
    FOTONA_LOPTION = (By.XPATH, "//div[@class='ant-select-item-option-content']")
    CHECK_BOX = (By.ID, "singleSession")
    ARROW = (By.XPATH, "//button[@type='button' and .//span[@aria-label='right']]")
    FOTONA_DATE = (By.XPATH, "//td[contains(@class,'ant-picker-cell')]//div[text()='12']")
    FOTONATIME_SLOT = (By.XPATH, "//span[text()='11:00 AM']")
    FOTONANO = (By.XPATH, "//span[normalize-space()='No']")
    FOTONAYES = (By.XPATH, "//span[normalize-space()='Yes']")
   

 
   
    
