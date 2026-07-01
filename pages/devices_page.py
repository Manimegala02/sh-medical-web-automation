from time import sleep

from locators.devices_locators import DevicesLocators
from utils.logger import log_based_on_input
from utils.api_utils import (
    click_button_by_path,
    capture_api_requests,
    Page_time_out
)
from utils.screenshot import take_screenshot
from pages.base_page import BasePage
import time


class DevicesPage(BasePage):

    def go_to_devices(self):
        self.click(DevicesLocators.DEVICES)
        time.sleep(5)

        log_based_on_input(
            sentence="Opening Devices page."
        )

        sleep(3)

        take_screenshot(
            self.driver,
            "Devices_Page"
        )

    def allergy_biologics(self):

        log_based_on_input(
            sentence="Opening Allergy(Drops)/Biologics device."
        )

        self.click(DevicesLocators.ALLERGY_BIOLOGICS)

        sleep(3)

        take_screenshot(
            self.driver,
            "Allergy_Biologics_Popup"
        )

        self.click(DevicesLocators.OK_BUTTON)
        # self.click(DevicesLocators.CHANGE_BUTTON)

        sleep(3)

        Page_time_out(self.driver)

        capture_api_requests(self.driver)

        take_screenshot(
            self.driver,
            "Allergy_Biologics_Success"
        )

    def pre_post_procedure(self):

        log_based_on_input(
            sentence="Opening Pre Post Procedure device."
        )

        self.click(DevicesLocators.PRE_POST_PROCEDURE)

        sleep(3)

        take_screenshot(
            self.driver,
            "Pre_Post_Procedure_Popup"
        )

        self.click(DevicesLocators.OK_BUTTON)
        # self.click(DevicesLocators.CHANGE_BUTTON)

        sleep(3)

        Page_time_out(self.driver)

        capture_api_requests(self.driver)

        take_screenshot(
            self.driver,
            "Pre_Post_Procedure_Success"
        )
    def visals(self):

        log_based_on_input(
            sentence="Opening Vials Allergy(Drops) device."
        )

        self.click(DevicesLocators.VISALS)

        sleep(3)

        take_screenshot(
            self.driver,
            "Vials_Allergy_Drops_Popup"
        )
        self.click(DevicesLocators.ORDER_VIALS_CLOSE_BUTTON )

        # self.click(DevicesLocators.OK_BUTTON)
        # self.click(DevicesLocators.CHANGE_BUTTON)

        sleep(3)

        Page_time_out(self.driver)

        capture_api_requests(self.driver)

        take_screenshot(
            self.driver,
            "Vials_Allergy_Drops_Success"
        )

    #     # def complete_device_flow(self):

    #     try:

    #         self.go_to_devices()

    #         self.allergy_biologics()

    #         self.pre_post_procedure()

    #         self.visals()

    #         take_screenshot(
    #             self.driver,
    #             "Devices_Flow_Completed"
    #         )

    #         log_based_on_input(
    #             sentence="Devices flow completed successfully."
    #         )

        # except Exception as e:

        #     take_screenshot(
        #         self.driver,
        #         "Devices_Flow_Failed"
        #     )

        #     log_based_on_input(
        #         sentence=f"Devices flow failed: {e}",
        #         log_type="error"
        #     )

        #     raise