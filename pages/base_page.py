from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from utils.screenshot import take_screenshot
from selenium.common.exceptions import ElementClickInterceptedException

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    # ✅ ADD THIS METHOD (THIS IS MISSING)
    def open(self, url):
        self.driver.get(url)

    def click(self, locator):
     element = self.wait.until(EC.presence_of_element_located(locator))
     self.driver.execute_script("arguments[0].click();", element)
    #  element = self.wait.until(EC.element_to_be_clickable(locator))
    #  element.click()

    def type(self, locator, text):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        time.sleep(0.5)

        try:
            element.click()
        except ElementClickInterceptedException:
            # Find out what's actually at that point and log it
            rect = self.driver.execute_script(
                "var r = arguments[0].getBoundingClientRect();"
                "return [r.x + r.width/2, r.y + r.height/2];",
                element
            )
            blocker = self.driver.execute_script(
                "return document.elementFromPoint(arguments[0], arguments[1]);",
                rect[0], rect[1]
            )
            blocker_html = self.driver.execute_script(
                "return arguments[0].outerHTML;", blocker
            ) if blocker else "None"
            print(f"BLOCKING ELEMENT at ({rect[0]}, {rect[1]}):\n{blocker_html[:500]}")
            take_screenshot(self.driver, "Click_Intercepted_Debug")

            # fall back to JS click so the test can continue
            self.driver.execute_script("arguments[0].click();", element)

        element.clear()
        element.send_keys(text)

    def scroll_and_click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        self.driver.execute_script("arguments[0].click();", element)
    def wait_for_url(self, partial_url):
        WebDriverWait(self.driver, 25).until(
            EC.url_contains(partial_url)
        )
    def find(self, locator):
     return self.wait.until(
        EC.visibility_of_element_located(locator)
    ) 
    def send_keys(self, locator, value):

        self.wait.until(
            EC.visibility_of_element_located(locator)
        ).send_keys(value)
    def get_text(self, locator):

        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).text
    def type(self, locator, text):
        """
        Clicks the field, clears ANY existing text (select-all + delete,
        which works reliably even on React/Ant Design controlled inputs
        where .clear() alone can fail to update component state),
        then types the new value.
        """
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        time.sleep(0.3)
 
        try:
            element.click()
        except ElementClickInterceptedException:
            self._log_blocking_element(element)
            self.driver.execute_script("arguments[0].click();", element)
 
        # Select all existing text and delete it before typing the new value
        element.send_keys(Keys.CONTROL, "a")
        element.send_keys(Keys.DELETE)
        element.send_keys(text)
 
        return element
    def wait_for_page_load(self):
        WebDriverWait(self.driver, 20).until(
            lambda d: d.execute_script(
                "return document.readyState"
            ) == "complete"
        )

     
       


   