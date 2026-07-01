import time

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from locators.insights_locators import InsightsLocators
import traceback

from utils.logger import log_based_on_input
from utils.screenshot import take_screenshot


class InsightsPage(BasePage):

    def verify_insights_page(self):

        log_based_on_input(
            sentence="Verifying Insights page loaded"
        )

        self.wait.until(
            EC.visibility_of_element_located(
                InsightsLocators.HEALTH_INSIGHTS
            )
        )

        take_screenshot(
            self.driver,
            "Insights_Page_Loaded"
        )
    def verify_biologics_card(self):

        log_based_on_input(
              sentence="Verifying Biologics card"
            )

        try:
            self.wait.until(
                EC.visibility_of_element_located(
                   InsightsLocators.BIOLOGICS_CARD
                )
            )
            take_screenshot(
                self.driver,
                "Biologics_Card_Visible"
            )
            log_based_on_input(
                sentence="Biologics card found"
            )

            

            return True

        except Exception as e:

            log_based_on_input(
                 sentence=f"Biologics card not found: {e}",
                log_type="error"
            )

            return False
    def click_order_now(self):

         log_based_on_input(
              sentence="Clicking Order Now button"
            )  

         self.click(
              InsightsLocators.Order_now_button
            )

         take_screenshot(
             self.driver,
             "Order_Now_Clicked"
            )
         self.driver.back()
         time.sleep(5)
    def click_fill_questionnaires(self):

        log_based_on_input(
           sentence="Clicking Fill Questionnaires button"
        )

        self.click(
          InsightsLocators.FILL_QUESTIONNAIRES_BUTTON
        )

        take_screenshot(
           self.driver,
           "Fill_Questionnaires_Clicked"
        )
          # Check whether questionnaire is already submitted
        if self.driver.find_elements(
             *InsightsLocators.QUESTIONNAIRE_ALREADY_SUBMITTED
            ):

          log_based_on_input(
             sentence="Questionnaire already submitted"
            )

          take_screenshot(
             self.driver,
             "Questionnaire_Already_Submitted"
            )

          return True
         # #Question 1
        self.click(
             InsightsLocators.Q1_OPTION1
        ) 
        # self.click(
        #      InsightsLocators.Q1_OPTION2
        # )
        # self.click(
        #      InsightsLocators.Q1_OPTION3
        # )
        # self.click(
        #      InsightsLocators.Q1_OPTION4
        # )  
        # self.click(
        #   InsightsLocators.Q1_OPTION5
        # )

        ## Question 2
        # self.click(
        #     InsightsLocators.Q2_OPTION1
        # )
        # self.click(
        #     InsightsLocators.Q2_OPTION2
        # )
        self.click(
            InsightsLocators.Q2_OPTION3
        )
        # self.click(
        #     InsightsLocators.Q2_OPTION4
        # )
        # self.click(
        #     InsightsLocators.Q2_OPTION5
        # )

       # #Question 3
        # self.click(
        #    InsightsLocators.Q3_OPTION1
        # )
        self.click(
           InsightsLocators.Q3_OPTION2
        )
        # self.click(
        #    InsightsLocators.Q3_OPTION3
        # )
        # self.click(
        #    InsightsLocators.Q3_OPTION4
        # )
        # self.click(
        #    InsightsLocators.Q3_OPTION5
        # )

        # Scroll down
        self.driver.execute_script(
            "window.scrollBy(0,600);"
        )

        # # Question 4
        # self.click(
        #     InsightsLocators.Q4_OPTION1
        # )
        # self.click(
        #     InsightsLocators.Q4_OPTION2
        # )
        # self.click(
        #     InsightsLocators.Q4_OPTION3
        # )
        self.click(
            InsightsLocators.Q4_OPTION4 
        )
        # self.click(
        #     InsightsLocators.Q4_OPTION5
        # )

        # # Question 5
        # self.click(
        #   InsightsLocators.Q5_OPTION1
        # )
        # self.click(
        #   InsightsLocators.Q5_OPTION2
        # )
        # self.click(
        #   InsightsLocators.Q5_OPTION3
        # )
        # self.click(
        #   InsightsLocators.Q5_OPTION4
        # )
        self.click(
          InsightsLocators.Q5_OPTION5
        )

        take_screenshot(
           self.driver,
            "Biologics_Questionnaire_Filled"
        )

        self.click(
          InsightsLocators.SUBMIT_BUTTON
        )

        log_based_on_input(
           sentence="Biologics Questionnaire Submitted"
        )

        time.sleep(3)

        take_screenshot(
          self.driver,
           "Biologics_Questionnaire_Submitted"
        )
        
        


    def verify_vitalogy_card(self):

        log_based_on_input(
            sentence="Verifying Vitalogy card"
        )

        try:
           self.wait.until(
              EC.visibility_of_element_located(
                  InsightsLocators.VITALOGY_CARD
                )
            )

           take_screenshot(
               self.driver,
               "Vitalogy_Card_Visible"
            )

           log_based_on_input(
               sentence="Vitalogy card found"
            )

           return True

        except Exception as e:

         log_based_on_input(
               sentence=f"Vitalogy card not found: {e}",
                log_type="error"
            )

         return False

    def verify_surgery_card(self):

        log_based_on_input(
            sentence="Verifying Surgery card"
        )

        try:

            # Verify Surgery Card
            self.wait.until(
                EC.visibility_of_element_located(
                    InsightsLocators.SURGERY_CARD
                )
            )

            take_screenshot(
                self.driver,
                "Surgery_Card_Visible"
            )

            # ==========================
            # BOOK NOW
            # ==========================
            self.wait.until(
                EC.element_to_be_clickable(
                    InsightsLocators.BOOK_NOW_BUTTON
                )
            ).click()

            self.wait.until(
                EC.visibility_of_element_located(
                    InsightsLocators.DEVICES_PAGE
                )
            )

            take_screenshot(
                self.driver,
                "Devices_Page_After_Book_Now_Click"
            )

            self.driver.back()

            # Wait until Insights page reloads
            self.wait.until(
                EC.visibility_of_element_located(
                    InsightsLocators.SURGERY_CARD
                )
            )

            # ==========================
            # POST OP INSTRUCTIONS
            # ==========================
            self.wait.until(
                EC.element_to_be_clickable(
                    InsightsLocators.POST_OP_INSTRUCTIONS_BUTTON
                )
            ).click()

            take_screenshot(
                self.driver,
                "Post_Op_Instructions_Visible"
            )

            self.click(
                InsightsLocators.HEALTH_INSIGHTS
            )

            self.wait.until(
                EC.visibility_of_element_located(
                    InsightsLocators.SURGERY_CARD
                )
            )

            # ==========================
            # SURGERY CHECKLIST
            # ==========================
            self.wait.until(
                EC.element_to_be_clickable(
                    InsightsLocators.SURGERY_CHECKLIST_BUTTON
                )
            ).click()

            take_screenshot(
                self.driver,
                "Surgery_Checklist_Visible"
            )

            self.click(
                InsightsLocators.HEALTH_INSIGHTS
            )

            self.wait.until(
                EC.visibility_of_element_located(
                    InsightsLocators.SURGERY_CARD
                )
            )

            log_based_on_input(
                sentence="Surgery card verified successfully"
            )

            return True

        except Exception as e:

            log_based_on_input(
                sentence=f"Surgery card not found: {e}",
                log_type="error"
            )

            take_screenshot(
                self.driver,
                "Surgery_Card_Failure"
            )

            return False
    def edit_surgery_dates(self):

        log_based_on_input(
            sentence="Clicking Edit Dates"
        )

        self.click(
            InsightsLocators.EDIT_DATES_BUTTON
        )

        self.wait.until(
            EC.visibility_of_element_located(
                InsightsLocators.SCHEDULE_SURGERY_MODAL
            )
        )

        take_screenshot(
            self.driver,
            "Schedule_Surgery_Popup"
        )

        # Date 1
        date1 = self.wait.until(
            EC.element_to_be_clickable(
                InsightsLocators.PREFERRED_DATE_1
            )
        )
        date1.clear()
        date1.send_keys("07/01/2026")
        time.sleep(5)

        # Date 2
        date2 = self.wait.until(
            EC.element_to_be_clickable(
                InsightsLocators.PREFERRED_DATE_2
            )
        )
        date2.clear()
        date2.send_keys("07/08/2026")
        

        # Date 3
        date3 = self.wait.until(
            EC.element_to_be_clickable(
                InsightsLocators.PREFERRED_DATE_3
            )
        )
        date3.clear()
        date3.send_keys("07/15/2026")

        take_screenshot(
            self.driver,
            "Dates_Updated"
        )

        self.click(
            InsightsLocators.SUBMIT_DATES_BUTTON
        )

        log_based_on_input(
            sentence="Updated surgery dates submitted"
        )

        take_screenshot(
            self.driver,
            "Dates_Submitted"
        )
        self.click(InsightsLocators.HEALTH_INSIGHTS)
        self.wait.until(
            EC.visibility_of_element_located(
                InsightsLocators.HEALTH_INSIGHTS
            )
        )
        time.sleep(5)
        take_screenshot(
            self.driver,
            "Back_to_Insights_After_Editing_Dates"
        )

    def verify_allergy_drops_card(self):

        try:

            log_based_on_input(
                sentence="Waiting for Allergy Drops card"
            )

            self.wait.until(
                EC.visibility_of_element_located(
                    InsightsLocators.ALLERGY_DROPS_CARD
                )
            )

            log_based_on_input(
                sentence="Allergy Drops card found"
            )

            take_screenshot(
                self.driver,
                "Allergy_Drops_Card_Visible"
            )

            log_based_on_input(
                sentence="Clicking Order Vials"
            )

            self.click(
                InsightsLocators.ORDER_VIALS
            )

            log_based_on_input(
                sentence="Order Vials clicked"
            )

            take_screenshot(
                self.driver,
                "Order_Vials_Clicked"
            )
            self.click(InsightsLocators.HEALTH_INSIGHTS)

            return True

        except Exception as e:

            print(f"ERROR => {e}")

            take_screenshot(
                self.driver,
                "Allergy_Drops_Failure"
            )

            return False
    def log_symptoms(self, symptom_text=None, validate_error=False):

        try:

            log_based_on_input(
                sentence="Opening Log Symptoms popup"
            )

            self.click(
                InsightsLocators.LOG_SYM
            )

            self.wait.until(
                EC.visibility_of_element_located(
                    InsightsLocators.LOG_DISCRIPTION
                )
            )

            take_screenshot(
                self.driver,
                "Log_Symptoms_Popup"
            )

            # Validation Scenario
            if validate_error:

                log_based_on_input(
                    sentence="Submitting without entering description"
                )

                self.click(
                    InsightsLocators.LOG_SUBMIT
                )

                self.wait.until(
                    EC.visibility_of_element_located(
                        InsightsLocators.SYMPTOMS_REQUIRED_ERROR
                    )
                )

                error_msg = self.driver.find_element(
                    *InsightsLocators.SYMPTOMS_REQUIRED_ERROR
                ).text

                log_based_on_input(
                    sentence=f"Validation Message Displayed: {error_msg}"
                )

                take_screenshot(
                    self.driver,
                    "Symptoms_Validation_Error"
                )

                self.click(
                    InsightsLocators.CLOSE_POPUP
                )

                return False

            # Default text if no text provided
            if symptom_text is None:

                symptom_text = (
                    "Automation Test - Mild throat irritation and itching "
                    "observed after taking allergy drops. No severe reaction "
                    "reported. Symptoms resolved within a short duration."
                )

            # Enter symptom description
            self.type(
                InsightsLocators.LOG_DISCRIPTION,
                symptom_text
            )

            log_based_on_input(
                sentence=f"Entered symptom description: {symptom_text}"
            )

            take_screenshot(
                self.driver,
                "Symptoms_Entered"
            )

            self.click(
                InsightsLocators.LOG_SUBMIT
            )

            log_based_on_input(
                sentence="Symptoms submitted successfully"
            )

            take_screenshot(
                self.driver,
                "Symptoms_Submitted"
            )
            time.sleep(5)

            return True

        except Exception as e:

            log_based_on_input(
                sentence=f"Failed to log symptoms: {e}",
                log_type="error"
            )

            take_screenshot(
                self.driver,
                "Log_Symptoms_Failure"
            )

            return False
        
    def complete_allergy_questionnaire(self):

        try:

            log_based_on_input(
                sentence="Opening Allergy Questionnaire"
            )

            self.click(
                InsightsLocators.ALLERGY_FILLQ
            )

            take_screenshot(
                self.driver,
                "Allergy_Questionnaire_Opened"
            )

            # --------------------------------------------------
            # Check if already submitted
            # --------------------------------------------------
            already_submitted = self.driver.find_elements(
                *InsightsLocators.QUESTIONNAIRE_ALREADY_SUBMITTED
            )

            if already_submitted:

                log_based_on_input(
                    sentence="Questionnaire already submitted"
                )

                take_screenshot(
                    self.driver,
                    "Questionnaire_Already_Submitted"
                )

                self.click(
                    InsightsLocators.CLOSE_POPUP
                )

                return True

            # --------------------------------------------------
            # Fill Questionnaire
            # --------------------------------------------------
            log_based_on_input(
                sentence="Filling Allergy Questionnaire"
            )

            self.click(
                InsightsLocators.Q1_No
            )

            self.click(
                InsightsLocators.Q2_Yes
            )

            self.click(
                InsightsLocators.Q3_No
            )

            self.driver.execute_script(
                "window.scrollBy(0,500);"
            )

            self.click(
                InsightsLocators.Q4_Yes
            )

            take_screenshot(
                self.driver,
                "Questionnaire_Answers_Selected"
            )

            # --------------------------------------------------
            # Vial Details
            # --------------------------------------------------
            vial_dropdown = self.wait.until(
                EC.element_to_be_clickable(
                    InsightsLocators.VIAL_DROPDOWN
                )
            )

            vial_dropdown.click()
            self.click(InsightsLocators.Vial_A)

            take_screenshot(
                self.driver,
                "After_Vial_Dropdown_Click"
            )

            # Open Drops dropdown
            drop_dropdown = self.wait.until(
                EC.element_to_be_clickable(
                    InsightsLocators.DROP_DROPDOWN
                )
            )

            drop_dropdown.click()

            # Select 3 drops
            self.click(
                InsightsLocators.Drop_3
            )

            self.type(
                InsightsLocators.Reaction,
                "Automation Test - No adverse reaction observed."
            )

            take_screenshot(
                self.driver,
                "Questionnaire_Before_Submit"
            )

            # --------------------------------------------------
            # Submit Form
            # --------------------------------------------------
            submit_btn = self.wait.until(
                EC.presence_of_element_located(
                    InsightsLocators.Submit_form
                )
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                submit_btn
            )

            time.sleep(1)

            try:
                submit_btn.click()
            except Exception:
                self.driver.execute_script(
                    "arguments[0].click();",
                    submit_btn
                )

            take_screenshot(
                self.driver,
                "Questionnaire_Submitted"
            )

            log_based_on_input(
                sentence="Allergy Questionnaire Submitted Successfully"
            )

            return True

        except Exception as e:

            log_based_on_input(
                sentence=f"Failed to complete allergy questionnaire: {e}",
                log_type="error"
            )

            take_screenshot(
                self.driver,
                "Questionnaire_Failed"
            )

            return False

    def verify_wellness_card(self):

        try:

            log_based_on_input(
                sentence="Locating Wellness card"
            )

            wellness_card = self.wait.until(
                EC.presence_of_element_located(
                    InsightsLocators.WELLNESS_CARD
                )
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                wellness_card
            )

            time.sleep(2)

            take_screenshot(
                self.driver,
                "Wellness_Card_Visible"
            )

            log_based_on_input(
                sentence="Wellness card found"
            )

            return True

        except Exception as e:

            log_based_on_input(
                sentence=f"Wellness card not found: {e}",
                log_type="error"
            )

            take_screenshot(
                self.driver,
                "Wellness_Card_Failure"
            )

            return False
    def verify_speech_language_pathology_card(self):

        try:

            log_based_on_input(
                sentence="Verifying Speech Language Pathology card"
            )

            # --------------------------------------------------
            # Verify card
            # --------------------------------------------------
            card = self.wait.until(
                EC.visibility_of_element_located(
                    InsightsLocators.SPEECH_LANGUAGE_PATHOLOGY_CARD
                )
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                card
            )

            take_screenshot(
                self.driver,
                "Speech_Language_Pathology_Card_Visible"
            )

            # --------------------------------------------------
            # Click Instructions
            # --------------------------------------------------
            instructions_btn = self.wait.until(
                EC.element_to_be_clickable(
                    InsightsLocators.SPEECH_LANGUAGE_PATHOLOGY_INSTRUCTIONS_BTN
                )
            )

            self.driver.execute_script(
                "arguments[0].click();",
                instructions_btn
            )

            take_screenshot(
                self.driver,
                "SLP_Instruction_Button_Clicked"
            )

            time.sleep(2)

            # --------------------------------------------------
            # Scenario 1: Already submitted
            # --------------------------------------------------
            try:

                submitted_banner = WebDriverWait(
                    self.driver,
                    5
                ).until(
                    EC.visibility_of_element_located(
                        InsightsLocators.DAILY_EXERCISE_REPORT_SUBMITTED
                    )
                )

                if submitted_banner:

                    log_based_on_input(
                        sentence="Exercise report already submitted"
                    )

                    take_screenshot(
                        self.driver,
                        "Daily_Exercise_Report_Already_Submitted"
                    )

                    return True

            except Exception:
                pass

            # --------------------------------------------------
            # Voice Quality Before Exercise
            # --------------------------------------------------
            self.wait.until(
                EC.visibility_of_element_located(
                    InsightsLocators.VOICE_QUALITY_BEFORE_EXERCISE
                )
            )

            log_based_on_input(
                sentence="Voice Quality screen displayed"
            )

            take_screenshot(
                self.driver,
                "Voice_Quality_Before_Exercise"
            )

            continue_btn = self.wait.until(
                EC.element_to_be_clickable(
                    InsightsLocators.CONTINUE_BUTTON
                )
            )

            self.driver.execute_script(
                "arguments[0].click();",
                continue_btn
            )

            take_screenshot(
                self.driver,
                "Continue_Clicked"
            )

            # --------------------------------------------------
            # Complete Exercises
            # --------------------------------------------------
            while True:

                mark_buttons = self.driver.find_elements(
                    *InsightsLocators.MARK_COMPLETE_BUTTON
                )

                for button in mark_buttons:

                    try:

                        self.driver.execute_script(
                            "arguments[0].scrollIntoView({block:'center'});",
                            button
                        )

                        if button.is_displayed() and button.is_enabled():

                            try:
                                button.click()

                            except Exception:
                                self.driver.execute_script(
                                    "arguments[0].click();",
                                    button
                                )

                            time.sleep(1)

                    except Exception:
                        pass

                try:

                    submit_btn = self.driver.find_element(
                        *InsightsLocators.SUBMIT_DAILY_EXERCISE_REPORT
                    )

                    if submit_btn.is_displayed():
                        break

                except Exception:
                    pass

                self.driver.execute_script(
                    "window.scrollBy(0,600);"
                )

                time.sleep(1)

            take_screenshot(
                self.driver,
                "All_Exercises_Completed"
            )

            # --------------------------------------------------
            # Submit Daily Exercise Report
            # --------------------------------------------------
            submit_btn = self.wait.until(
                EC.element_to_be_clickable(
                    InsightsLocators.SUBMIT_DAILY_EXERCISE_REPORT
                )
            )

            self.driver.execute_script(
                "arguments[0].click();",
                submit_btn
            )

            take_screenshot(
                self.driver,
                "Submit_Daily_Exercise_Report_Clicked"
            )

            # --------------------------------------------------
            # Voice Quality After Exercise
            # --------------------------------------------------
            self.wait.until(
                EC.visibility_of_element_located(
                    InsightsLocators.VOICE_QUALITY_AFTER_EXERCISE
                )
            )

            take_screenshot(
                self.driver,
                "Voice_Quality_After_Exercise"
            )

            next_btn = self.wait.until(
                EC.element_to_be_clickable(
                    InsightsLocators.NEXT_BUTTON
                )
            )

            self.driver.execute_script(
                "arguments[0].click();",
                next_btn
            )

            take_screenshot(
                self.driver,
                "Next_Button_Clicked"
            )

            # --------------------------------------------------
            # Effort Rating Popup
            # --------------------------------------------------
            self.wait.until(
                EC.visibility_of_element_located(
                    InsightsLocators.EFFORT_RATING_POPUP
                )
            )

            take_screenshot(
                self.driver,
                "Effort_Rating_Popup"
            )

            finish_btn = self.wait.until(
                EC.element_to_be_clickable(
                    InsightsLocators.FINISH_AND_SUBMIT_BUTTON
                )
            )

            self.driver.execute_script(
                "arguments[0].click();",
                finish_btn
            )

            take_screenshot(
                self.driver,
                "Finish_And_Submit_Clicked"
            )

            # --------------------------------------------------
            # Wait for success page OR redirect
            # --------------------------------------------------
            try:

                WebDriverWait(
                    self.driver,
                    20
                ).until(
                    EC.visibility_of_element_located(
                        InsightsLocators.DAILY_EXERCISE_REPORT_SUBMITTED
                    )
                )

                take_screenshot(
                    self.driver,
                    "Daily_Exercise_Report_Submitted"
                )

            except Exception:

                log_based_on_input(
                    sentence="Submitted banner not displayed. Checking page redirect..."
                )

                WebDriverWait(
                    self.driver,
                    20
                ).until(
                    lambda d: "instructions" not in d.current_url
                )

            # --------------------------------------------------
            # Navigate back to Insights
            # --------------------------------------------------
            try:

                self.click(
                    InsightsLocators.HEALTH_INSIGHTS
                )

                take_screenshot(
                    self.driver,
                    "Returned_To_Insights"
                )

            except Exception:
                pass

            log_based_on_input(
                sentence="Speech Language Pathology flow completed successfully"
            )

            return True

        except Exception as e:
    

            log_based_on_input(
                sentence=f"Speech Language Pathology flow failed: {str(e)}",
                log_type="error"
            )

            print(traceback.format_exc())

            take_screenshot(
                self.driver,
                "Speech_Language_Pathology_Failed"
            )

            return False
        
        
    # def verify_health_card(self):

    #     try:

    #         log_based_on_input(
    #             sentence="Verifying Health card"
    #         )

    #         card = self.wait.until(
    #             EC.visibility_of_element_located(
    #                 InsightsLocators.HEALTH_CARD
    #             )
    #         )

    #         self.driver.execute_script(
    #             "arguments[0].scrollIntoView({block:'center'});",
    #             card
    #         )

    #         take_screenshot(
    #             self.driver,
    #             "Health_Card_Visible"
    #         )

    #         return True

    #     except Exception as e:

    #         log_based_on_input(
    #             sentence=f"Health card not found: {e}",
    #             log_type="error"
    #         )

    #         return False
    # def verify_weather_card(self):

        # try:

        #     log_based_on_input(
        #         sentence="Verifying Weather card"
        #     )

        #     card = self.wait.until(
        #         EC.visibility_of_element_located(
        #             InsightsLocators.WEATHER_CARD
        #         )
        #     )

        #     self.driver.execute_script(
        #         "arguments[0].scrollIntoView({block:'center'});",
        #         card
        #     )

        #     take_screenshot(
        #         self.driver,
        #         "Weather_Card_Visible"
        #     )

        #     return True

        # except Exception as e:

        #     log_based_on_input(
        #         sentence=f"Weather card not found: {e}",
        #         log_type="error"
        #     )

        #     return False
    def verify_sleep_therapy_bookings_card(self):

        try:

            log_based_on_input(
                sentence="Verifying Sleep Therapy Bookings card"
            )

            card = self.wait.until(
                EC.visibility_of_element_located(
                    InsightsLocators.SLEEP_THERAPY_BOOKINGS_CARD
                )
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                card
            )

            take_screenshot(
                self.driver,
                "Sleep_Therapy_Bookings_Visible"
            )

            return True

        except Exception as e:

            log_based_on_input(
                sentence=f"Sleep Therapy Bookings card not found: {e}",
                log_type="error"
            )

            return False

    def get_booking_id(self):

        card = self.wait.until(
            EC.visibility_of_element_located(
                InsightsLocators.SLEEP_THERAPY_BOOKINGS_CARD
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            card
        )

        time.sleep(2)

        booking_element = self.wait.until(
            EC.visibility_of_element_located(
                InsightsLocators.BOOKING_ID
            )
        )

        booking_id = booking_element.text.strip()

        log_based_on_input(
            sentence=f"Booking ID Found : {booking_id}"
        )

        return booking_id