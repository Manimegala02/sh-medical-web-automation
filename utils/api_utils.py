from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def click_button_by_path(driver, xpath):
    WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, xpath))
    ).click()


def Page_time_out(driver, timeout=20):
    driver.implicitly_wait(timeout)


def capture_api_requests(driver):
    # Add your network capture logic here
    pass

def click_button(driver, locator):

    WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable(locator)
    ).click()