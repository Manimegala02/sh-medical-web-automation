import time

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from locators.programs_locators import ProgramsLocators
from utils.helpers import scroll_to
from utils.logger import log_based_on_input
from utils.api_utils import (
    click_button,
    capture_api_requests
)
from utils.screenshot import take_screenshot


class ProgramsPage(BasePage):
    """
    Page object covering all Programs-tab join/booking flows:
      - Navigation into Programs
      - Biologics / SLIT join
      - Surgery join
      - Wellness join
      - Speech Language Pathology join
      - Audiology join
      - LACE AI Program join
      - Sleep & Snoring booking + survey
      - Fotona booking
    """

    # ------------------------------------------------------------------ #
    # Navigation
    # ------------------------------------------------------------------ #
    def go_to_programs(self):
        self.click(ProgramsLocators.PROGRAMS_TAB)
        log_based_on_input(
            sentence="Entering Programs tab"
        )

    def click_more(self):
        self.click(ProgramsLocators.MORE_1)
        time.sleep(5)
        self.click(ProgramsLocators.CLOSE_1)

    def click_explore_now(self):
        self.click(ProgramsLocators.EXPLORE_NOW)

    # ------------------------------------------------------------------ #
    # Biologics / SLIT join flow
    # ------------------------------------------------------------------ #
    def select_biologics_program(self):
        self.click(ProgramsLocators.JOIN_BIOLOGICS)
    def fill_form_biologics(self):
        # MRN is readonly sometimes -> skip if not editable
        time.sleep(5)
        self.type(ProgramsLocators.MRN_INPUT, "2345")

        provider_dropdown = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable(ProgramsLocators.PROVIDER_DROPDOWN)
        )
        provider_dropdown.click()
        self.click(ProgramsLocators.PROVIDER_OPTION)

        # Address field
        self.type(ProgramsLocators.ADDRESS_LINE1, "198, 3rd cross, ECITY")
        self.click(ProgramsLocators.JOIN_BUTTON)
    def select_slit_program(self):
        self.click(ProgramsLocators.JOIN_SLIT)

    def fill_form_slit(self):
        # MRN is readonly sometimes -> skip if not editable
        time.sleep(5)
        # self.type(ProgramsLocators.MRN_INPUT, "2345")

        provider_dropdown = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable(ProgramsLocators.PROVIDER_DROPDOWN)
        )
        provider_dropdown.click()
        self.click(ProgramsLocators.PROVIDER_OPTION)

        # Address field
        # self.type(ProgramsLocators.ADDRESS_LINE1, "198, 3rd cross, ECITY")
        self.click(ProgramsLocators.JOIN_BUTTON)

    # ------------------------------------------------------------------ #
    # Surgery join flow
    # ------------------------------------------------------------------ #
    def click_more2(self):
        self.click(ProgramsLocators.SURGERY_MORE)
        time.sleep(5)
        self.click(ProgramsLocators.DASHBOARD)
        self.click(ProgramsLocators.MORE_2)
        time.sleep(5)
        self.click(ProgramsLocators.CLOSE_1)
        time.sleep(5)

    def select_surgery_join(self):
        self.click(ProgramsLocators.JOIN_NOW_SH_SURGERY)

    def fill_form_surgery(self):
        # Dates
        self.type(ProgramsLocators.DATE1, "07/13/2026")
        self.type(ProgramsLocators.DATE2, "07/15/2026")
        self.find(ProgramsLocators.DATE3).send_keys("07/23/2026", Keys.ENTER)
        time.sleep(5)

        # self.click(ProgramsLocators.SURGERY_TYPE_INPUT)
        sh_drop = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable(ProgramsLocators.SURGERY_TYPE_INPUT)
        )
        sh_drop.click()
        self.click(ProgramsLocators.SURGERY_OPTION)

        # Provider dropdown
        provider_dropdown = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable(ProgramsLocators.PROVIDER_DROPDOWN)
        )
        provider_dropdown.click()
        self.click(ProgramsLocators.PROVIDER_OPTION)

        # Submit
        self.click(ProgramsLocators.SUBMIT_BUTTON)

    # ------------------------------------------------------------------ #
    # SH Wellness join flow
    # ------------------------------------------------------------------ #
    def click_wellnessmore(self):
        self.click(ProgramsLocators.WELLNESS_MORE)
        time.sleep(5)
        self.click(ProgramsLocators.DASHBOARD)
        time.sleep(5)

    def select_wellness_join(self):
        self.click(ProgramsLocators.JOIN_NOW_WELLNESS)

    def fill_form_wellness(self):
        time.sleep(10)
        # self.type(ProgramsLocators.MRN_INPUT, "2345")
        provider_dropdown = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable(ProgramsLocators.PROVIDER_DROPDOWN)
        )
        provider_dropdown.click()
        self.click(ProgramsLocators.PROVIDER_OPTION)
        # self.type(ProgramsLocators.ADDRESS_LINE1, "198, 3rd cross, ECITY")
        self.click(ProgramsLocators.JOIN_Wellness)

    # ------------------------------------------------------------------ #
    # SH Speech Language Pathology
    # ------------------------------------------------------------------ #
    # def click_more4(self):
        # self.click(ProgramsLocators.Speech_MORE)
        # time.sleep(5)
        # self.click(ProgramsLocators.CLOSE_1)
        # self.click(ProgramsLocators.Speech_KnowMORE)
        # time.sleep(5)
        # self.click(ProgramsLocators.DASHBOARD)
        # time.sleep(5)

    def select_speech_join(self):
        self.click(ProgramsLocators.Speech_JOIN)

    def fill_form_speech(self):
        time.sleep(10)
        # self.type(ProgramsLocators.MRN_INPUT, "2345")

        dropdown = self.wait.until(
            EC.element_to_be_clickable(ProgramsLocators.Speech_Dropdown)
        )
        dropdown.click()

        take_screenshot(self.driver, "Speech_Dropdown_Opened")

        option = self.wait.until(
            EC.element_to_be_clickable(ProgramsLocators.Speech_Option)
        )
        self.driver.execute_script("arguments[0].click();", option)

        take_screenshot(self.driver, "Speech_Provider_Selected")
        self.click(ProgramsLocators.COUGHING_THROAT_CLEARING)

        join_btn = self.wait.until(
            EC.element_to_be_clickable(ProgramsLocators.JOIN_BUTTON)
        )
        join_btn.click()

    # ------------------------------------------------------------------ #
    # SH Audiology
    # ------------------------------------------------------------------ #
    def click_more3(self):
        self.click(ProgramsLocators.MORE_3)
        time.sleep(5)
        self.click(ProgramsLocators.CLOSE_1)

    def select_audiology_join(self):
        self.click(ProgramsLocators.SH_AUDIOLOGY)
        time.sleep(5)
        self.click(ProgramsLocators.JOIN_NOW_VITALOGY)
        self.click(ProgramsLocators.VITALOGY_JOIN)
        # self.click(ProgramsLocators.VIT_EXPLORE)

    # ------------------------------------------------------------------ #
    # LACE AI Program
    # ------------------------------------------------------------------ #
    def select_lace_ai_join(self):
        self.click(ProgramsLocators.SH_AUDIOLOGY)
        # time.sleep(20)
        self.click(ProgramsLocators.LACE_AI_JOIN)

        element = self.wait.until(
            EC.element_to_be_clickable(ProgramsLocators.LACE_AI_JOIN)
        )

        # use JS click (more reliable for Ant Design UI)
        self.driver.execute_script("arguments[0].click();", element)
        time.sleep(5)

    def fill_form_lace_ai(self):
        self.wait.until(
            EC.element_to_be_clickable(ProgramsLocators.ENT_DROPDOWN)
        ).click()
        self.click(ProgramsLocators.ENT_OPTION)
        time.sleep(5)

        # self.wait.until(EC.element_to_be_clickable(ProgramsLocators.AP_DROPDOWN)).click()
        # self.click(ProgramsLocators.AP_OPTION)
        # self.click(ProgramsLocators.CANAL)
        # self.click(ProgramsLocators.ITE)
        # self.click(ProgramsLocators.BTE)
        self.click(ProgramsLocators.SBTE)
        # self.click(ProgramsLocators.RIC)
        # self.click(ProgramsLocators.IMPLANT)
        # self.click(ProgramsLocators.NONE)
        time.sleep(5)

        self.click(ProgramsLocators.SH_YES)
        # self.click(ProgramsLocators.SH_No)
        # self.click(ProgramsLocators.SH_OTHER)
        self.click(ProgramsLocators.CPAY)
        time.sleep(5)

        # self.click(ProgramsLocators.BACK)
        # time.sleep(5)
        self.click(ProgramsLocators.NEXT_BENT)
        time.sleep(5)

        # self.click(ProgramsLocators.BACK)
        # time.sleep(5)
        self.click(ProgramsLocators.PAY_ENT)
        time.sleep(5)
         # self.click(ProgramsLocators.CARD)
        mobile = self.find(ProgramsLocators.MOBILE_INPUT)
        mobile.click()
        mobile.send_keys(Keys.CONTROL, "a")

        # Delete it
        mobile.send_keys(Keys.DELETE)

        # Enter new number
        mobile.send_keys("+915454545454")
        # self.wait.until(EC.element_to_be_clickable(ProgramsLocators.MOBILE_INPUT)).send_keys("5454545454")

        self.type(ProgramsLocators.CARDNO, "4242424242424242")
        self.type(ProgramsLocators.CARDEXP, "10/28")
        self.type(ProgramsLocators.CARDCVV, "345")
        time.sleep(10)

        self.type(ProgramsLocators.HOLDER_NAME, "Mani")
        time.sleep(5)

        # self.click(ProgramsLocators.SAVEPAYMENT)
        # time.sleep(10)

        self.click(ProgramsLocators.FINALPAY)
        time.sleep(5)

    # ------------------------------------------------------------------ #
    # Sleep & Snoring
    # ------------------------------------------------------------------ #
    # def click_more5(self):
    #     self.click(ProgramsLocators.MORE_4)
    #     time.sleep(5)
    #     self.click(ProgramsLocators.CLOSE_1)

    def select_sleep_snoring_join(self):  # edit insurance button
        self.click(ProgramsLocators.SH_SLEEP_SNORING)
        time.sleep(5)

    def fill_form_home_sleep_snoring(self):
        self.click(ProgramsLocators.HOME_SLEEP_BOOK)
        time.sleep(5)

        self.type(ProgramsLocators.HEIGHT_FEET, "5")
        self.type(ProgramsLocators.HEIGHT_FEET, Keys.ENTER)
        self.type(ProgramsLocators.HEIGHT_INCHES, "7")
        self.type(ProgramsLocators.HEIGHT_INCHES, Keys.ENTER)
        self.type(ProgramsLocators.WEIGHT_INPUT, "60")
        self.type(ProgramsLocators.WEIGHT_INPUT, Keys.ENTER)
        time.sleep(5)

        self.click(ProgramsLocators.OPTION_HOME_SLEEP)
        self.click(ProgramsLocators.OPTION_DIAGNOSED)
        self.click(ProgramsLocators.OPTION_OTHER)

        wait = WebDriverWait(self.driver, 10)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.OPTION_DIAGNOSED)
        )
        option.click()
        time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.SNORE_YES)
        )
        option.click()
        time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.SNORE_NO))
        # option.click()
        # time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.CHOKINHG_YES)
        )
        option.click()
        time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.CHOKING_NO))
        # option.click()
        # time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.BREATHING_YES)
        )
        option.click()
        time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.BREATHING_NO))
        # option.click()
        # time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.TIRED_YES)
        )
        option.click()
        time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.TIRED_NO))
        # option.click()
        # time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.REFRESH_YES))
        # option.click()
        time.sleep(2)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.REFRESH_NO)
        )
        option.click()
        time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.AWAKE_YES))
        # option.click()
        # time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.AWAKE_NO)
        )
        option.click()
        time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.COMFORTABLE_YES)
        )
        option.click()
        time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.COMFORTABLE_NO))
        # option.click()
        # time.sleep(5)

        # Epworth scale
        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.EPWORTH_NOCHANCE))
        # option.click()
        # time.sleep(5)
        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.EPWORTH_SLIGHT))
        # option.click()
        # time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.EPWORTH_MODERATE)
        )
        option.click()
        time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.EPWORTH_HIGH))
        # option.click()
        # time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.TV_NOCHANCE))
        # option.click()
        # time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.TV_SLIGHT)
        )
        option.click()
        time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.TV_MODERATE))
        # option.click()
        # time.sleep(5)
        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.TV_HIGH))
        # option.click()
        # time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.MEETING_NOCHANCE))
        # option.click()
        # time.sleep(5)
        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.MEETING_SLIGHT))
        # option.click()
        # time.sleep(5)
        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.MEETING_MODERATE))
        # option.click()
        # time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.MEETING_HIGH)
        )
        option.click()
        time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.CAR_NOCHANCE)
        )
        option.click()
        # time.sleep(5)
        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.CAR_SLIGHT))
        # option.click()
        # time.sleep(5)
        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.CAR_MODERATE))
        # option.click()
        # time.sleep(5)
        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.CAR_HIGH))
        # option.click()
        # time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.LYING_NOCHANCE))
        # option.click()
        # time.sleep(5)
        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.LYING_SLIGHT))
        # option.click()
        # time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.LYING_MODERATE)
        )
        option.click()
        time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.LYING_HIGH))
        # option.click()
        # time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.SITTING_NOCHANCE))
        # option.click()
        # time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.SITTING_SLIGHT)
        )
        option.click()
        time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.SITTING_MODERATE))
        # option.click()
        # time.sleep(5)
        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.SITTING_HIGH))
        # option.click()
        # time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.LUNCH_NOCHANCE))
        # option.click()
        # time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.LUNCH_SLIGHT)
        )
        option.click()
        time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.LUNCH_MODERATE))
        # option.click()
        # time.sleep(5)
        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.LUNCH_HIGH))
        # option.click()
        # time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.LIGHT_NOCHANCE)
        )
        option.click()
        time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.LIGHT_SLIGHT))
        # option.click()
        # time.sleep(5)

        option = wait.until(
            EC.element_to_be_clickable(ProgramsLocators.LIGHT_MODERATE)
        )
        option.click()
        time.sleep(5)

        # option = wait.until(EC.element_to_be_clickable(ProgramsLocators.LIGHT_HIGH))
        # option.click()
        # time.sleep(5)

        # log_based_on_input(sentence="Selecting CPAP therapy answer as Yes")
        # option = wait.until(
        #     EC.element_to_be_clickable(ProgramsLocators.CPAP_YES)
        # )
        # option.click()
        # time.sleep(5)

        # log_based_on_input(sentence="Selecting CPAP usage value 5")
        # value5 = self.driver.find_element(*ProgramsLocators.SLIDER_VALUE_5)
        # self.driver.execute_script("arguments[0].click();", value5)

        # log_based_on_input(sentence="Entering CPAP comments")
        # self.send_keys(
        #     ProgramsLocators.DISAREA,
        #     "CPAP therapy is helping me sleep better."
        # )

        # log_based_on_input(sentence="Submitting CPAP survey")
        # option.click()
        # time.sleep(2)

        option = wait.until(EC.element_to_be_clickable(ProgramsLocators.CPAP_NO))
        option.click()
        time.sleep(5)

        self.click(ProgramsLocators.SUBMIT_SLEEPBOOK)
        self.wait.until(
            EC.element_to_be_clickable(ProgramsLocators.LOCATION_DROPDOWN)
        ).click()
        self.click(ProgramsLocators.LOCATION_OPTION)
        time.sleep(5)

        self.wait.until(EC.element_to_be_clickable(ProgramsLocators.ORDERING_PROVIDER)).click()
        self.click(ProgramsLocators.ORDERINGPROVIDER_OPTION)
        time.sleep(5)
        self.click(ProgramsLocators.SELF_PAY )
        # time.sleep(5)
        # self.wait.until(EC.element_to_be_clickable(ProgramsLocators.PRIMARY_DROPDOWN)).click()
        # self.click(ProgramsLocators.PRIMARY_OPTION)
        time.sleep(5)
        self.click(ProgramsLocators.NEXT_BUTTON)
        time.sleep(5)
        self.click(ProgramsLocators.SLEEPSTUDY_DATE)
        self.click(ProgramsLocators.TIME_SLOT)
        time.sleep(5)
        # self.click(ProgramsLocators.GO_BACK)
        self.click(ProgramsLocators.NEXT_BTIME)
        time.sleep(10)
         # self.click(ProgramsLocators.GO_BACK)
        self.click(ProgramsLocators.NEXT_BTIME)
        time.sleep(5)
        self.click(ProgramsLocators.NEXT_BTIME)
        time.sleep(5)
        # self.click(ProgramsLocators.CARD)
        mobile = self.find(ProgramsLocators.MOBILE_INPUT)
        mobile.click()
        mobile.send_keys(Keys.CONTROL, "a")

        # Delete it
        mobile.send_keys(Keys.DELETE)

        # Enter new number
        mobile.send_keys("+915454545454")
        # self.wait.until(EC.element_to_be_clickable(ProgramsLocators.MOBILE_INPUT)).send_keys("5454545454")

        self.type(ProgramsLocators.CARDNO, "4242424242424242")
        self.type(ProgramsLocators.CARDEXP, "10/28")
        self.type(ProgramsLocators.CARDCVV, "345")
        time.sleep(10)

        self.type(ProgramsLocators.HOLDER_NAME, "Mani")
        time.sleep(5)

        self.click(ProgramsLocators.SAVEPAYMENT)
        time.sleep(10)

        self.click(ProgramsLocators.DONEBUTTON)
        time.sleep(5)

    # ------------------------------------------------------------------ #
    # Fotona booking
    # ------------------------------------------------------------------ #
    def fill_form_fotona(self):
        # self.wait.until(EC.element_to_be_clickable(ProgramsLocators.FOTONA_BOOK)).click()
        self.click(ProgramsLocators.FOTONA_BOOK)
        time.sleep(10)

        self.wait.until(
            EC.element_to_be_clickable(ProgramsLocators.LOCATION_DROPDOWN)
        ).click()
        self.click(ProgramsLocators.FOTONA_LOPTION)
        time.sleep(5)

        self.click(ProgramsLocators.CHECK_BOX)
        self.click(ProgramsLocators.NEXT_BUTTON)
        self.click(ProgramsLocators.ARROW)
        time.sleep(5)

        self.click(ProgramsLocators.FOTONA_DATE)
        self.click(ProgramsLocators.FOTONATIME_SLOT)
        time.sleep(5)

        # self.click(ProgramsLocators.GO_BACK)
        self.click(ProgramsLocators.NEXT_BTIME)
        time.sleep(5)

        self.click(ProgramsLocators.FOTONAYES)
        # self.click(ProgramsLocators.FOTONANO)
        time.sleep(5)

        self.click(ProgramsLocators.DONEBUTTON)
































# from asyncio import wait

# from pages.base_page import BasePage
# from locators.programs_locators import ProgramsLocators
# from utils.helpers import scroll_to
# import time
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from utils.logger import log_based_on_input
# from utils.api_utils import (
#     click_button,
#     capture_api_requests
# )
# from utils.screenshot import take_screenshot

# class ProgramsPage(BasePage):

#     def go_to_programs(self):
#         self.click(ProgramsLocators.PROGRAMS_TAB)
#         log_based_on_input(
#             sentence="Entering Programs tab"
#         )
#     # def click_more(self):
#     #     self.click(ProgramsLocators.MORE_1)
#     #     time.sleep(5)
#     #     self.click(ProgramsLocators.CLOSE_1)

#     # def click_explore_now(self):
#     #    self.click(ProgramsLocators.EXPLORE_NOW)

#     # # def select_biologics_program(self):
#     # #     self.click(ProgramsLocators.JOIN_BIOLOGICS)

#     # def select_slit_program(self):
#     #     self.click(ProgramsLocators.JOIN_SLIT)

#     # def fill_form(self):
#     #     # MRN is readonly sometimes → skip if not editable
#     #     time.sleep(5)
#     #     # self.type(ProgramsLocators.MRN_INPUT, "2345")

#     #     provider_dropdown = WebDriverWait(self.driver, 20).until(
#     #          EC.element_to_be_clickable(ProgramsLocators.PROVIDER_DROPDOWN)
#     #     )

#     #     provider_dropdown.click()
#     #     self.click(ProgramsLocators.PROVIDER_OPTION)

#     #     # ✅ Address field
#     #     # self.type(ProgramsLocators.ADDRESS_LINE1, "198, 3rd cross, ECITY")
#     #     self.click(ProgramsLocators.JOIN_BUTTON)
#     #     #-------------------surgery join flow----------------#
#     # def click_more2(self):
#     #     self.click(ProgramsLocators.SURGERY_MORE)
#     #     time.sleep(5)
#     #     self.click(ProgramsLocators.DASHBOARD)
#     #     self.click(ProgramsLocators.MORE_2)
#     #     time.sleep(5)
#     #     self.click(ProgramsLocators.CLOSE_1)  
#     #     time.sleep(5)

#     # def select_surgery_join(self):
#     #     # Click Join Now
#     #     self.click(ProgramsLocators.JOIN_NOW_SH_SURGERY)
#     # def fill_form(self):
#     #     # Dates
#     #     self.type(ProgramsLocators.DATE1, "07/13/2026")
#     #     self.type(ProgramsLocators.DATE2, "07/15/2026")
#     #     self.find(ProgramsLocators.DATE3).send_keys("07/23/2026", Keys.ENTER)
#     #     time.sleep(5)
#     #     # self.click(ProgramsLocators.SURGERY_TYPE_INPUT)
#     #     shdrop = WebDriverWait(self.driver, 20).until(
#     #          EC.element_to_be_clickable(ProgramsLocators.SURGERY_TYPE_INPUT)
#     #     )

#     #     shdrop.click()
#     #     self.click(ProgramsLocators.SURGERY_OPTION)

#     #     # Provider dropdown
#     #     provider_dropdown = WebDriverWait(self.driver, 20).until(
#     #          EC.element_to_be_clickable(ProgramsLocators.PROVIDER_DROPDOWN)
#     #     )
#     #     provider_dropdown.click()
#     #     self.click(ProgramsLocators.PROVIDER_OPTION)

#     #     # Submit
#     #     self.click(ProgramsLocators.SUBMIT_BUTTON)   
#     #--------------------SH Wellness join flow----------------#
#     # def click_wellnessmore(self):
#     #     self.click(ProgramsLocators.WELLNESS_MORE)
#     #     time.sleep(5)
#     #     self.click(ProgramsLocators.DASHBOARD)
#     #     time.sleep(5)
#     # def select_wellness_join(self):
#     #     # Click Join Now
#     #    self.click(ProgramsLocators.JOIN_NOW_WELLNESS)
#     # def fill_form(self):
#     #     time.sleep(10)
#     #     # self.type(ProgramsLocators.MRN_INPUT, "2345")
#     #     # self.click(ProgramsLocators.PROVIDER_DROPDOWN)
#     #     provider_dropdown = WebDriverWait(self.driver, 20).until(
#     #          EC.element_to_be_clickable(ProgramsLocators.PROVIDER_DROPDOWN)
#     #     )
#     #     provider_dropdown.click()
#     #     self.click(ProgramsLocators.PROVIDER_OPTION)
#     #     # self.type(ProgramsLocators.ADDRESS_LINE1, "198, 3rd cross, ECITY")
#     #     self.click(ProgramsLocators.JOIN_Wellness)
#     #    #--------------------SH Speech Language Pathology----------------#
#     def click_more4(self):
#         # self.click(ProgramsLocators.Speech_MORE)
#         # time.sleep(5)
#         # self.click(ProgramsLocators.CLOSE_1)
#         self.click(ProgramsLocators.Speech_KnowMORE)
#         # time.sleep(5)
#         self.click(ProgramsLocators.DASHBOARD)
#         # time.sleep(5)
#     # def select_speech_join(self):
#     #     # Click Join Now
#     #       self.click(ProgramsLocators.Speech_JOIN)
#     # def fill_form(self):
#     #     time.sleep(10)
#     #     # self.type(ProgramsLocators.MRN_INPUT, "2345")
#     #     # self.click(ProgramsLocators.PROVIDER_DROPDOWN)

#     #     dropdown = self.wait.until(
#     #         EC.element_to_be_clickable(
#     #             ProgramsLocators.Speech_Dropdown
#     #         )
#     #     )

#     #     dropdown.click()

#     #     take_screenshot(
#     #         self.driver,
#     #         "Speech_Dropdown_Opened"
#     #     )

#     #     option = self.wait.until(
#     #         EC.element_to_be_clickable(
#     #             ProgramsLocators.Speech_Option
#     #         )
#     #     )

#     #     self.driver.execute_script(
#     #         "arguments[0].click();",
#     #         option
#     #     )

#     #     take_screenshot(
#     #         self.driver,
#     #         "Speech_Provider_Selected"
#     #     )

#     #     join_btn = self.wait.until(
#     #         EC.element_to_be_clickable(
#     #             ProgramsLocators.JOIN_BUTTON
#     #         )
#     #     )

#     #     join_btn.click()
        
#      #------SH Audiology----------#
#     # def click_more3(self):
#     #     self.click(ProgramsLocators.MORE_3)
#     #     time.sleep(5)
#     #     self.click(ProgramsLocators.CLOSE_1)  
#     # def select_audiology_join(self):
#     #     self.click(ProgramsLocators.SH_AUDIOLOGY)
#     #     time.sleep(5)
#     #     self.click(ProgramsLocators.JOIN_NOW_VITALOGY)
#     #     self.click(ProgramsLocators.VITALOGY_JOIN)
#     #     self.click(ProgramsLocators.VIT_EXPLORE)
        
#     #----------LACE AI Program----------# 
#     # def select_lace_ai_join(self):
#     #     self.click(ProgramsLocators.SH_AUDIOLOGY)
#     #     # time.sleep(20)
#     #     self.click(ProgramsLocators.LACE_AI_JOIN)
#     #     element = self.wait.until(
#     #       EC.element_to_be_clickable(ProgramsLocators.LACE_AI_JOIN)
#     #     )

#     # # use JS click (more reliable for Ant Design UI)
#     #     self.driver.execute_script("arguments[0].click();", element)
#     #     time.sleep(5)

#     # def fill_form(self):
#     #  self.wait.until(EC.element_to_be_clickable(ProgramsLocators.ENT_DROPDOWN)).click()
#     #  self.click(ProgramsLocators.ENT_OPTION)
#     #  time.sleep(5)
#     # #  self.wait.until(EC.element_to_be_clickable(ProgramsLocators.AP_DROPDOWN)).click()
#     # #  self.click(ProgramsLocators.AP_OPTION)
#     # #  self.click(ProgramsLocators.CANAL)
#     # #  self.click(ProgramsLocators.ITE)
#     # #  self.click(ProgramsLocators.BTE)
#     #  self.click(ProgramsLocators.SBTE)
#     # #  self.click(ProgramsLocators.RIC)
#     # #  self.click(ProgramsLocators.IMPLANT)
#     # #  self.click(ProgramsLocators.NONE)
#     #  time.sleep(5)
#     #  self.click(ProgramsLocators.SH_YES)
#     # #  self.click(ProgramsLocators.SH_No)
#     # #  self.click(ProgramsLocators.SH_OTHER)
#     #  self.click(ProgramsLocators.CPAY)
#     #  time.sleep(5)
#     # #  self.click(ProgramsLocators.BACK)
#     # #  time.sleep(5)
#     #  self.click(ProgramsLocators.NEXT_BENT)
#     #  time.sleep(5)
#     # #  self.click(ProgramsLocators.BACK)
#     # #  time.sleep(5)
#     #  self.click(ProgramsLocators.PAY_ENT)
#     #  time.sleep(5)
#     #  self.click(ProgramsLocators.FINALPAY)
#     #  time.sleep(5)
#     #-----------------Sleep & Snoring-----------------------------#
#     # def click_more4(self):
#     #     self.click(ProgramsLocators.MORE_4)
#     #     time.sleep(5)
#     #     self.click(ProgramsLocators.CLOSE_1) 
#     # def select_sleep_snoring_join(self): #edit insurence button#
#     #     self.click(ProgramsLocators.SH_SLEEP_SNORING)
#     #     time.sleep(5)  
#     # def fill_form(self):
#     #     self.click(ProgramsLocators.HOME_SLEEP_BOOK) 
#     #     time.sleep(5)  
#     #     self.type(ProgramsLocators.HEIGHT_FEET, "5")
#     #     self.type(ProgramsLocators.HEIGHT_FEET, Keys.ENTER)
#     #     self.type(ProgramsLocators.HEIGHT_INCHES, "7")
#     #     self.type(ProgramsLocators.HEIGHT_INCHES, Keys.ENTER)
#     #     self.type(ProgramsLocators.WEIGHT_INPUT, "60")
#     #     self.type(ProgramsLocators.WEIGHT_INPUT, Keys.ENTER)
#     #     time.sleep(5)
#     #     self.click(ProgramsLocators.OPTION_HOME_SLEEP)
#     #     self.click(ProgramsLocators.OPTION_DIAGNOSED)
#     #     self.click(ProgramsLocators.OPTION_OTHER)
#     #     wait = WebDriverWait(self.driver, 10)

#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.OPTION_DIAGNOSED)
#     #     )

#     #     option.click()
#     #     time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.SNORE_YES)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.SNORE_NO)
#     #     # )

#     #     # option.click()
#     #     # time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.CHOKINHG_YES)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.CHOKING_NO)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.BREATHING_YES)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.BREATHING_NO)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.TIRED_YES)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.TIRED_NO)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators. REFRESH_YES)
#     #     # )
#     #     # option.click()
#     #     time.sleep(2)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.REFRESH_NO)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.AWAKE_YES)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.AWAKE_NO)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.COMFORTABLE_YES)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.COMFORTABLE_NO)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.EPWORTH_NOCHANCE)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.EPWORTH_SLIGHT)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.EPWORTH_MODERATE)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.EPWORTH_HIGH)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.TV_NOCHANCE)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.TV_SLIGHT)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.TV_MODERATE)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.TV_HIGH)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators. MEETING_NOCHANCE)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.MEETING_SLIGHT)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.MEETING_MODERATE)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.MEETING_HIGH)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.CAR_NOCHANCE)
#     #     )
#     #     option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.CAR_SLIGHT)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.CAR_MODERATE)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.CAR_HIGH)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.LYING_NOCHANCE)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.LYING_SLIGHT)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.LYING_MODERATE)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.LYING_HIGH)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.SITTING_NOCHANCE)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.SITTING_SLIGHT)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.SITTING_MODERATE)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.SITTING_HIGH)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.LUNCH_NOCHANCE)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.LUNCH_SLIGHT)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.LUNCH_MODERATE)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.LUNCH_HIGH)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.LIGHT_NOCHANCE)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.LIGHT_SLIGHT)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.LIGHT_MODERATE)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.LIGHT_HIGH)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     log_based_on_input(
#     #         sentence="Selecting CPAP therapy answer as Yes"
#     #     )

#     #     option = wait.until(
#     #         EC.element_to_be_clickable(ProgramsLocators.CPAP_YES)
#     #     )
#     #     option.click()
#     #     time.sleep(5)
#     #     log_based_on_input(
#     #         sentence="Selecting CPAP usage value 5"
#     #     )

#     #     value5 = self.driver.find_element(
#     #         *ProgramsLocators.SLIDER_VALUE_5
#     #     )

#     #     self.driver.execute_script(
#     #         "arguments[0].click();",
#     #         value5
#     #     )

#     #     log_based_on_input(
#     #         sentence="Entering CPAP comments"
#     #     )

#     #     self.send_keys(
#     #         ProgramsLocators.DISAREA,
#     #         "CPAP therapy is helping me sleep better."
#     #     )

#     #     log_based_on_input(
#     #         sentence="Submitting CPAP survey"
#     #     )
#     #     option.click()
#     #     time.sleep(2)
        
#     #     # option = wait.until(
#     #     #     EC.element_to_be_clickable(ProgramsLocators.CPAP_NO)
#     #     # )
#     #     # option.click()
#     #     # time.sleep(5)
#     #     self.click(ProgramsLocators. SUBMIT_SLEEPBOOK)
#         # self.wait.until(EC.element_to_be_clickable(ProgramsLocators.LOCATION_DROPDOWN)).click()
#         # self.click(ProgramsLocators.LOCATION_OPTION)
#         # time.sleep(5)
#         # self.wait.until(EC.element_to_be_clickable(ProgramsLocators.ORDERING_PROVIDER)).click()
#         # self.click(ProgramsLocators.ORDERINGPROVIDER_OPTION)
#         # time.sleep(5)
#         # self.click(ProgramsLocators.SELF_PAY )
#         # # time.sleep(5)
#         # # self.wait.until(EC.element_to_be_clickable(ProgramsLocators.PRIMARY_DROPDOWN)).click()
#         # # self.click(ProgramsLocators.PRIMARY_OPTION)
#         # time.sleep(5)
#         # self.click(ProgramsLocators.NEXT_BUTTON)
#         # time.sleep(5)
#         # self.click(ProgramsLocators.SLEEPSTUDY_DATE)
#         # self.click(ProgramsLocators.TIME_SLOT)
#         # time.sleep(5)
#         # # self.click(ProgramsLocators.GO_BACK)
#         # self.click(ProgramsLocators.NEXT_BTIME)
#         # time.sleep(10)
#         #  # self.click(ProgramsLocators.GO_BACK)
#         # self.click(ProgramsLocators.NEXT_BTIME)
#         # time.sleep(5)
#         # self.click(ProgramsLocators.NEXT_BTIME)
#         # time.sleep(5)
#         # # self.click(ProgramsLocators.CARD)
#         # mobile = self.find(ProgramsLocators.MOBILE_INPUT)
#         # mobile.click()
#         # mobile.send_keys(Keys.CONTROL, "a")

#         # # Delete it
#         # mobile.send_keys(Keys.DELETE)

#         # # Enter new number
#         # mobile.send_keys("+915454545454")
#         # # self.wait.until(EC.element_to_be_clickable(ProgramsLocators.MOBILE_INPUT)).send_keys("5454545454")
#         # self.type(ProgramsLocators.CARDNO, "4242424242424242")
#         # self.type(ProgramsLocators.CARDEXP, "10/28")
#         # self.type(ProgramsLocators.CARDCVV, "345")
#         # time.sleep(10)
#         # self.type(ProgramsLocators.HOLDER_NAME, "Mani")
#         # time.sleep(5)
#         # self.click(ProgramsLocators.SAVEPAYMENT)
#         # time.sleep(10)
#         # self.click(ProgramsLocators.DONEBUTTON)
#         # time.sleep(5)
#     # def fill_form(self):
#     #     # self.wait.until(EC.element_to_be_clickable(ProgramsLocators.FOTONA_BOOK)).click() 
#     #     self.click(ProgramsLocators.FOTONA_BOOK)
#     #     time.sleep(10)
#     #     self.wait.until(EC.element_to_be_clickable(ProgramsLocators.LOCATION_DROPDOWN)).click()
#     #     self.click(ProgramsLocators.FOTONA_LOPTION)
#     #     time.sleep(5)
#     #     self.click(ProgramsLocators.CHECK_BOX)
#     #     self.click(ProgramsLocators.NEXT_BUTTON)
#     #     self.click(ProgramsLocators.ARROW)
#     #     time.sleep(5)
#     #     self.click(ProgramsLocators.FOTONA_DATE)
#     #     self.click(ProgramsLocators.FOTONATIME_SLOT)
#     #     time.sleep(5)
#     #       # self.click(ProgramsLocators.GO_BACK)
#     #     self.click(ProgramsLocators.NEXT_BTIME)
#     #     time.sleep(5)
#     #     self.click(ProgramsLocators.FOTONAYES)
#     #     # self.click(ProgramsLocators.FOTONANO)
#     #     time.sleep(5)
#     #     self.click(ProgramsLocators.DONEBUTTON)
    
        
        

        
        
        