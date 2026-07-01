from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def scroll_to(driver, locator):
    element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(locator)
    )
    driver.execute_script("arguments[0].scrollIntoView(true);", element)
    