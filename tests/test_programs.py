from locators.programs_locators import ProgramsLocators
from pages.login_page import LoginPage
from pages.programs_page import ProgramsPage
from utils.screenshot import take_screenshot
import time


def test_programs_flow(driver, config):

    login = LoginPage(driver)
    programs = ProgramsPage(driver)

    # login.open_login(config["base_url"])
    # login.login(config["phone"], config["otp"])
    login.open_login(config["base_url_email"])
    login.login(config["email"], config["password"])

    time.sleep(5)

    # ---------------- Biologics join flow ---------------- #
    programs.go_to_programs()
    # programs.click_more()
    programs.click_explore_now()

    programs.select_biologics_program()
    programs.fill_form_biologics()

    programs.wait_for_url(ProgramsLocators.INSIGHTS_URL)
    take_screenshot(driver, "Biologics_Completed")

    # ---------------- SLIT join flow ---------------- #
    programs.go_to_programs()
    programs.click_explore_now()

    programs.select_slit_program()
    programs.fill_form_slit()

    programs.wait_for_url(ProgramsLocators.INSIGHTS_URL)
    take_screenshot(driver, "SLIT_Completed")

    # ---------------- Surgery join flow ---------------- #
    programs.go_to_programs()
    # programs.click_more2()
    programs.select_surgery_join()
    programs.fill_form_surgery()
    take_screenshot(driver, "Surgery_Completed")
    programs.wait_for_url(ProgramsLocators.INSIGHTS_URL)

    # ---------------- SH Wellness ---------------- #
    programs.go_to_programs()
    # programs.click_wellnessmore()
    programs.select_wellness_join()
    programs.fill_form_wellness()
    take_screenshot(driver, "Wellness_Completed")
    programs.wait_for_url(ProgramsLocators.INSIGHTS_URL)

    # ---------------- SH Speech Language Pathology ---------------- #
    programs.go_to_programs()
    # programs.click_more4()
    programs.select_speech_join()
    programs.fill_form_speech()
    take_screenshot(driver, "Speech_Language_Pathology_Completed")
    programs.wait_for_url(ProgramsLocators.INSIGHTS_URL)

    # ---------------- SH Audiology ---------------- #
    programs.go_to_programs()
    # programs.click_more3()
    programs.select_audiology_join()
    take_screenshot(driver, "Audiology_Completed")
    programs.wait_for_url(ProgramsLocators.INSIGHTS_URL)

    # ---------------- SH LACE AI ---------------- #
    programs.go_to_programs()
    programs.select_lace_ai_join()
    programs.fill_form_lace_ai()
    take_screenshot(driver, "LACE_AI_Completed")

    # ---------------- SH Sleep & Snoring ---------------- #
    programs.go_to_programs()
    # programs.click_more5()
    programs.select_sleep_snoring_join()
    time.sleep(5)
    # take_screenshot(driver, "Sleep_Snoring_Completed")

    # ---------------- Home Sleep Device ---------------- #
    programs.fill_form_home_sleep_snoring()
    take_screenshot(driver, "Home_Sleep_Device_Completed")

    # ---------------- Fotona NightLase ---------------- #
    programs.fill_form_fotona()
    take_screenshot(driver, "Fotona_NightLase_Completed")











# from locators.programs_locators import ProgramsLocators
# from pages.login_page import LoginPage
# from pages.programs_page import ProgramsPage
# from utils.screenshot import take_screenshot
# import time

# def test_programs_flow(driver, config):

#     login = LoginPage(driver)
#     programs = ProgramsPage(driver)

#     # login.open_login(config["base_url"])
#     # login.login(config["phone"], config["otp"])
#     login.open_login(config["base_url_email"])
#     login.login(config["email"], config["password"])
    
#     time.sleep(5)
#     programs.go_to_programs()   # ✅ FIXED
#     # programs.click_more()
#     programs.click_explore_now()

#     programs.select_biologics_program()
#     programs.fill_form()
    
#     programs.wait_for_url(ProgramsLocators.INSIGHTS_URL)
#     take_screenshot(driver, "Biologics_Completed")
    
#     programs.go_to_programs()
#     programs.click_explore_now()

#     programs.select_slit_program()
#     programs.fill_form()
  
#     programs.wait_for_url(ProgramsLocators.INSIGHTS_URL)
#     take_screenshot(driver, "SLIT_Completed")
#     #---------surgery join flow----------------#
#     programs.go_to_programs()   # ✅ FIXED
#     # programs.click_more2()
#     # programs.wait_for_url(ProgramsLocators.INSIGHTS_URL)
#     programs.select_surgery_join()
#     programs.fill_form()
#     take_screenshot(driver, "Surgery_Completed")
#     programs.wait_for_url(ProgramsLocators.INSIGHTS_URL)
#     #-------SH Wellness-----#
#     programs.go_to_programs()
#     # programs.click_wellnessmore()
#     # programs.wait_for_url(ProgramsLocators.INSIGHTS_URL)    
#     programs.select_wellness_join()
#     programs.fill_form()
#     take_screenshot(driver, "Wellness_Completed")
#     programs.wait_for_url(ProgramsLocators.INSIGHTS_URL)
#     #--------------------SH Speech Language Pathology----------------#
#     programs.go_to_programs() 
#     programs.click_more4()
#     programs.select_speech_join()
#     programs.fill_form()
#     take_screenshot(driver, "Speech_Language_Pathology_Completed")
#     programs.wait_for_url(ProgramsLocators.INSIGHTS_URL)
#     #------SH Audiology----------#
#     programs.go_to_programs() 
#     programs.click_more3()
#     programs.select_audiology_join()
#     take_screenshot(driver, "Audiology_Completed")
#     programs.wait_for_url(ProgramsLocators.INSIGHTS_URL)
#      #------SH LACE AI----------# 
#     programs.go_to_programs() 
#     programs.select_lace_ai_join()
#     programs.fill_form()
#     take_screenshot(driver, "LACE_AI_Completed")
#     #-------SH Sleep & Snoring------#
#     programs.go_to_programs() 
#     # programs.click_more4()
#     programs.select_sleep_snoring_join()
#     time.sleep(5)
#     take_screenshot(driver, "Sleep_Snoring_Completed")
#     # -------Home Sleep Device------#
#     programs.fill_form()
#     take_screenshot(driver, "Home_Sleep_Device_Completed")
#     # --------Fotona NightLase-------#
#     programs.fill_form()
#     take_screenshot(driver, "Fotona_NightLase_Completed")

    
    

    


    