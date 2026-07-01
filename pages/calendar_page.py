import time
import json

from pages.base_page import BasePage
from locators.calendar_locator import CalendarLocators
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger

logger = get_logger(__name__)



class CalendarPage(BasePage):
    def open_program(self):

        self.click(CalendarLocators.PROGRAMS_TAB)

        self.click(CalendarLocators.EXPLORE_NOW)

        self.click(CalendarLocators.FOTONA_PROGRAM)

        self.wait.until(EC.element_to_be_clickable(CalendarLocators.LOCATION_DROPDOWN)).click()
        self.click(CalendarLocators.LOCATION_OPTION)

        self.click(CalendarLocators.NEXT_BTN)
        time.sleep(5)

    def navigate_to_august_2026(self):

        for _ in range(12):

            month = self.get_text(
                CalendarLocators.CURRENT_MONTH
            )

            print("Current Month :", month)

            if "August 2026" in month:

                print("Reached August 2026")
                break

            self.click(
                CalendarLocators.NEXT_MONTH_BTN
            )

            time.sleep(2)

    def select_august_14(self):

        self.click(CalendarLocators.AUG_14)

        print("Selected August 14")

        time.sleep(3)

    def navigate_back(self):

        self.click(
            CalendarLocators.PREVIOUS_MONTH_BTN
        )

        print("Navigated Back To Previous Month")

        time.sleep(5)

    def validate_wrong_api_date(self):

        logs = self.driver.get_log("performance")

        found_bug = False

        print("\n========== API LOGS ==========\n")

        for log in logs:

            try:

                message = json.loads(
                    log["message"]
                )["message"]

                if (
                    message["method"]
                    ==
                    "Network.requestWillBeSent"
                ):

                    resource_type = (
                        message["params"]
                        .get("type", "")
                    )

                    if resource_type in ["XHR", "Fetch"]:

                        request = (
                            message["params"]["request"]
                        )

                        url = request.get(
                            "url",
                            ""
                        )

                        post_data = request.get(
                            "postData",
                            ""
                        )

                        print("API URL :", url)

                        if post_data:

                            print(
                                "Payload :",
                                post_data
                            )

                        print("-" * 80)

                        if (
                            "2026-07-14" in post_data
                            or
                            "2026-07-14" in url
                        ):

                            found_bug = True

                            print(
                                "\nBUG FOUND : "
                                "July 14 sent instead "
                                "of August 14"
                            )

            except Exception:
                pass

        return found_bug