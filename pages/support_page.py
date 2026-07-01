from time import sleep

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys

from locators.support_locators import SupportLocators
from utils.logger import log_based_on_input
from utils.api_utils import (
    click_button,
    capture_api_requests
)
from utils.screenshot import take_screenshot
from pages.base_page import BasePage


class SupportPage(BasePage):
    """
    Page object covering the Support section:
      - Support landing page
      - Troubleshoot (Blood Pressure / Thermometer device issues)
      - Technical issue submission
      - Clinic issue submission (with clinic dropdown selection)
    """

    # ------------------------------------------------------------------ #
    # Navigation
    # ------------------------------------------------------------------ #
    def support_page(self):
        log_based_on_input(
            sentence="Navigating to Support page"
        )
        self.click(SupportLocators.SUPPORT)
        sleep(2)
        take_screenshot(self.driver, "Support_Page")

    def open_troubleshoot(self):
        log_based_on_input(
            sentence="Opening Troubleshoot section"
        )
        self.click(SupportLocators.LED_ISSUE)
        sleep(2)
        take_screenshot(self.driver, "Troubleshoot_Opened")

    # ------------------------------------------------------------------ #
    # Shared helper: fills the Issue/Description form and submits.
    # Used by both open_technical() and open_clinic() to avoid duplication.
    # ------------------------------------------------------------------ #
    def fill_issue_form(
        self,
        issue_text="Sample issue for testing",
        description_text="This is a sample description for testing purposes."
    ):
        issue = self.wait.until(
            EC.visibility_of_element_located(SupportLocators.ISSURES)
        )
        issue.click()
        issue.send_keys(Keys.CONTROL, "a")
        issue.send_keys(Keys.DELETE)
        issue.send_keys(issue_text)

        description = self.wait.until(
            EC.visibility_of_element_located(SupportLocators.DISCRIPTION)
        )
        description.click()
        description.send_keys(Keys.CONTROL, "a")
        description.send_keys(Keys.DELETE)
        description.send_keys(description_text)

        submit_btn = self.wait.until(
            EC.element_to_be_clickable(SupportLocators.SUBMIT)
        )
        submit_btn.click()

    # ------------------------------------------------------------------ #
    # Troubleshoot sub-issues
    # ------------------------------------------------------------------ #
    def open_blood_pressure_issue(self):
        log_based_on_input(
            sentence="Opening Blood Pressure device issue"
        )

        # Defensive: re-enter Troubleshoot in case a previous action
        # navigated away from the list.
        self.click(SupportLocators.LED_ISSUE)
        sleep(1)

        self.click(SupportLocators.BLOOD_PRESSURE)

        capture_api_requests(self.driver)

        take_screenshot(self.driver, "Blood_Pressure_Issue")

    def open_thermometer_issue(self):
        log_based_on_input(
            sentence="Opening Thermometer device issue"
        )

        # Defensive: re-enter Troubleshoot in case Blood Pressure
        # navigated away from the list.
        self.click(SupportLocators.LED_ISSUE)
        sleep(1)

        self.click(SupportLocators.THERMOMETER)

        capture_api_requests(self.driver)

        take_screenshot(self.driver, "Thermometer_Issue")

    # ------------------------------------------------------------------ #
    # Technical issue submission
    # ------------------------------------------------------------------ #
    def open_technical(self):
        log_based_on_input(
            sentence="Opening Technical issue form"
        )

        self.click(SupportLocators.TECHNICAL)
        self.fill_issue_form()

        sleep(5)
        take_screenshot(self.driver, "Technical_Page")

    # ------------------------------------------------------------------ #
    # Clinic issue submission (requires selecting a clinic first)
    # ------------------------------------------------------------------ #
    def open_clinic(self):
        log_based_on_input(
            sentence="Opening Clinic issue form"
        )

        self.click(SupportLocators.CLINIC)

        dropdown = self.wait.until(
            EC.element_to_be_clickable(SupportLocators.Dropdown)
        )
        dropdown.click()

        option = self.wait.until(
            EC.element_to_be_clickable(SupportLocators.Dropdown_Option)
        )
        option.click()

        self.click(SupportLocators.TECHNICAL)
        self.fill_issue_form()

        sleep(2)
        take_screenshot(self.driver, "Clinic_Page")








# from time import sleep

# from locators.support_locators import SupportLocators
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import WebDriverWait

# from utils.logger import log_based_on_input
# from utils.api_utils import (
#     click_button,
#     capture_api_requests
# )
# from utils.screenshot import take_screenshot
# from pages.base_page import BasePage

    
# class SupportPage(BasePage):
#     def support_page(self):

#         log_based_on_input(
#             sentence="Navigating to Support page"
#         )
#         self.click(SupportLocators.SUPPORT)

#         sleep(2)

#         take_screenshot(
#             self.driver,
#             "Support_Page"
#         )


#     def open_troubleshoot(self):

#         log_based_on_input(
#             sentence="Opening Troubleshoot section"
#         )

#         self.click(SupportLocators.LED_ISSUE)

#         sleep(2)

#         take_screenshot(
#             self.driver,
#             "Troubleshoot_Opened"
#         )

#     def open_blood_pressure_issue(self):

#         self.click(SupportLocators.BLOOD_PRESSURE)

#         capture_api_requests(self.driver)

#         take_screenshot(
#             self.driver,
#             "Blood_Pressure_Issue"
#         )

#     def open_thermometer_issue(self):

#         self.click(SupportLocators.THERMOMETER)

#         capture_api_requests(self.driver)

#         take_screenshot(
#             self.driver,
#             "Thermometer_Issue"
#         )

#     def open_technical(self):

#         self.click(SupportLocators.TECHNICAL)
#         issue = WebDriverWait(self.driver, 10).until(
#             EC.visibility_of_element_located(
#                 SupportLocators.ISSURES
#             )
#         )
#         issue.send_keys("Sample issue for testing")


#         description = WebDriverWait(self.driver, 10).until(
#             EC.visibility_of_element_located(
#                SupportLocators.DISCRIPTION
#             )
#         )
#         description.send_keys(
#             "This is a sample description for testing purposes."
#         )


#         submit_btn = WebDriverWait(self.driver, 10).until(
#             EC.element_to_be_clickable(
#               SupportLocators.SUBMIT
#             )
#        )
#         submit_btn.click()
       

#         sleep(5)

#         take_screenshot(
#             self.driver,
#             "Technical_Page"
#         )
#     def open_clinic(self):

#         self.click(SupportLocators.CLINIC)
#         # self.click(SupportLocators.Dropdown)
#         dropdown = WebDriverWait(self.driver, 20).until(
#             EC.element_to_be_clickable(
#               SupportLocators.Dropdown
#             )
#         )
#         dropdown.click()
#         option = WebDriverWait(self.driver, 10).until(
#             EC.element_to_be_clickable(
#               SupportLocators.Dropdown_Option
#             )
#         )
#         option.click()
#         self.click(SupportLocators.TECHNICAL)
#         issue = WebDriverWait(self.driver, 10).until(
#             EC.visibility_of_element_located(
#                 SupportLocators.ISSURES
#             )
#         )
#         issue.send_keys("Sample issue for testing")


#         description = WebDriverWait(self.driver, 10).until(
#             EC.visibility_of_element_located(
#                SupportLocators.DISCRIPTION
#             )
#         )
#         description.send_keys(
#             "This is a sample description for testing purposes."
#         )
#         submit_btn = WebDriverWait(self.driver, 10).until(
#             EC.element_to_be_clickable(
#               SupportLocators.SUBMIT
#             )
#        )
#         submit_btn.click()
        
        

#         sleep(2)

#         take_screenshot(
#             self.driver,
#             "Clinic_Page"
#         )

    # def complete_support_flow(self):

    #     self.open_troubleshoot()

    #     self.open_led_issue()

    #     self.open_blood_pressure_issue()

    #     self.open_thermometer_issue()

    #     self.open_technical()