import time

from pages.login_page import LoginPage
from pages.programs_page import ProgramsPage
from pages.calendar_page import CalendarPage


def test_calendar_api_bug(driver, config):

    login = LoginPage(driver)
    programs = ProgramsPage(driver)
    calendar = CalendarPage(driver)

    login.open_login(config["base_url_email"])
    login.login(config["email"], config["password"])

    time.sleep(5)

    calendar.open_program()

    calendar.navigate_to_august_2026()

    calendar.select_august_14()

    calendar.navigate_back()

    bug_found = calendar.validate_wrong_api_date()

    assert bug_found, (
        "Expected wrong API date bug "
        "was NOT found"
    )