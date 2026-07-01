import time

from pages.login_page import LoginPage
from pages.insights_page import InsightsPage


def test_insights_page(driver, config):

    login = LoginPage(driver)
    insights = InsightsPage(driver)
    # login.open_login(config["base_url"])
    # login.login(config["phone"], config["otp"])
    login.open_login(config["base_url_email"])
    login.login(config["email"], config["password"])

    time.sleep(5)

    insights.verify_insights_page()

    assert insights.verify_biologics_card()
    insights.click_fill_questionnaires()

    insights.click_order_now()
   

    assert insights.verify_vitalogy_card()

    assert insights.verify_surgery_card()
    insights.edit_surgery_dates()

    assert insights.verify_allergy_drops_card()

    insights.log_symptoms()
    insights.complete_allergy_questionnaire()
    assert insights.verify_wellness_card()
    assert insights.verify_speech_language_pathology_card()
    # assert insights.verify_health_card()

    assert insights.verify_sleep_therapy_bookings_card()

    booking_id = insights.get_booking_id()

    assert booking_id, "Booking ID not found"

    print(f"Booking ID: {booking_id}")