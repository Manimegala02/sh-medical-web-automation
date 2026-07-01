import time

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage
from locators.profile_locators import ProfileLocators
from utils.helpers import scroll_to
from utils.logger import log_based_on_input
from utils.screenshot import take_screenshot


class ProfilePage(BasePage):
    """
    Page object covering the Profile page edit flows:
      - Basic Details
      - Health Details
      - Location Details
      - Insurance Details / Payment Details
    """

    # ------------------------------------------------------------------ #
    # Navigation
    # ------------------------------------------------------------------ #
    def go_to_profile(self):
        self.click(ProfileLocators.PROFILE_ICON)
        time.sleep(5)
        log_based_on_input(
            sentence="Opening Profile page"
        )

    # ------------------------------------------------------------------ #
    # Basic Details
    # ------------------------------------------------------------------ #
    def edit_basic_details(self):
        log_based_on_input(
            sentence="Editing Basic Details"
        )

        self.click(ProfileLocators.EDIT_BASIC_DETAILS)
        time.sleep(5)

        take_screenshot(self.driver, "Basic_Details_Modal_Opened")

        # self.type(ProfileLocators.FIRST_NAME, "Mani")
        # self.type(ProfileLocators.LAST_NAME, "Megala")
        # self.type(ProfileLocators.EMAIL, "manimegala.saiware@gmail.com")
        # self.type(ProfileLocators.HFEET, "5")
        # self.type(ProfileLocators.HINCHES, "7")
        # self.type(ProfileLocators.WEIGHT_INPUT, "70")

        self.click(ProfileLocators.UPDATE)
        time.sleep(5)

        take_screenshot(self.driver, "Basic_Details_Updated")

        # self.click(ProfileLocators.CLOSE_BUTTON)
        # time.sleep(5)

    # ------------------------------------------------------------------ #
    # Health Details
    # ------------------------------------------------------------------ #
    def edit_health_details(self):
        log_based_on_input(
            sentence="Editing Health Details"
        )

        # self.click(ProfileLocators.HEALTH_EDIT_DETAILS)
        self.wait.until(
            EC.element_to_be_clickable(ProfileLocators.HEALTH_EDIT_DETAILS)
        ).click()
        time.sleep(5)

        take_screenshot(self.driver, "Health_Details_Modal_Opened")
        self.type(ProfileLocators.TSTEPS,"7000")
        self.type(ProfileLocators.TCAL, "400")


        self.click(ProfileLocators.UPDATE)
        time.sleep(5)

        take_screenshot(self.driver, "Health_Details_Updated")

        # self.click(ProfileLocators.CLOSE_HEALTH)
        # time.sleep(5)

    # ------------------------------------------------------------------ #
    # Location Details
    # ------------------------------------------------------------------ #
    def edit_location_details(self):
        log_based_on_input(
            sentence="Editing Location Details"
        )

        self.click(ProfileLocators.LOCATION_EDIT_DETAILS)
        time.sleep(5)

        take_screenshot(self.driver, "Location_Details_Modal_Opened")

        self.type(ProfileLocators.ADDRESS_LINE1, "hgdhgaj")
        self.type(ProfileLocators.CITY, "trytu")
        self.type(ProfileLocators.STATE, "uyuyt")
        self.type(ProfileLocators.ZIP, "91230")

        self.click(ProfileLocators.UPDATE)
        time.sleep(5)

        take_screenshot(self.driver, "Location_Details_Updated")

        # self.click(ProfileLocators.CLOSE_BUTTON)
        time.sleep(5)

    # ------------------------------------------------------------------ #
    # Insurance Details
    # ------------------------------------------------------------------ #
    def edit_insurance_details(self):
        log_based_on_input(
            sentence="Editing Insurance Details"
        )

        self.click(ProfileLocators.INSURENCE)
        time.sleep(5)

        take_screenshot(self.driver, "Insurance_Modal_Opened")

        self.wait.until(
            EC.element_to_be_clickable(ProfileLocators.DROP_INSURENCE)
        ).click()
        self.click(ProfileLocators.DROP_INSOPTION)
        time.sleep(5)

        self.click(ProfileLocators.UPDATE)
        time.sleep(5)

        take_screenshot(self.driver, "Insurance_Updated")

        # self.click(ProfileLocators.CLOSE_BUTTON)
        time.sleep(5)

    # ------------------------------------------------------------------ #
    # Payment Details
    # ------------------------------------------------------------------ #
    def edit_payment_details(self):
        log_based_on_input(
            sentence="Editing Payment Details"
        )

        self.click(ProfileLocators.PAYMENT_DETAILS_EDIT)
        time.sleep(5)

        take_screenshot(self.driver, "Payment_Details_Opened")










# from asyncio import wait

# from pages.base_page import BasePage
# from locators.profile_locators import ProfileLocators
# from utils.helpers import scroll_to
# import time
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait


# class ProfilePage(BasePage):

#     def go_to_profile(self):
#         self.click(ProfileLocators.PROFILE_ICON)
#         time.sleep(5)
#     def click_edit(self):
#         self.click(ProfileLocators.EDIT_BASIC_DETAILS) 
#         # time.sleep(5) 
#         # self.click(ProfileLocators.UPDATE) 
#         time.sleep(5)
#         self.click(ProfileLocators.CLOSE_BUTTON) 
#         time.sleep(5)
#         self.click(ProfileLocators.HEALTH_EDIT_DETAILS)
#         time.sleep(5) 
#         self.click(ProfileLocators.UPDATE) 
#         time.sleep(5)
#         self.click(ProfileLocators.CLOSE_HEALTH) 
#         time.sleep(5)
#         self.click(ProfileLocators.LOCATION_EDIT_DETAILS) 
#         time.sleep(5) 
#         # self.type(ProfileLocators.ADDRESS_LINE1, "hgdhgaj") 
#         # self.type(ProfileLocators.CITY, "trytu")
#         # self.type(ProfileLocators.STATE, "uyuyt")
#         # self.type(ProfileLocators.ZIP, "91230")
#         # self.click(ProfileLocators.UPDATE) 
#         self.click(ProfileLocators.CLOSE_BUTTON) 
#         # #Click dropdown
#         self.click(ProfileLocators.INSURENCE)
#         time.sleep(5)
#         self.wait.until(EC.element_to_be_clickable(ProfileLocators.DROP_INSURENCE)).click()
#         self.click(ProfileLocators.DROP_INSOPTION)
#         time.sleep(5)
#         self.click(ProfileLocators.UPDATE)
#         self.click(ProfileLocators.CLOSE_BUTTON)
#         self.click(ProfileLocators.PAYMENT_DETAILS_EDIT)
#         time.sleep(5)
#         self.driver.quit()