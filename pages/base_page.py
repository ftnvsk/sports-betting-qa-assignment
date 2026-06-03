# Shared Selenium helpers so I do not repeat wait/click code in every test.
# Basically wait for the element, then act.

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

WAIT_SECONDS = 15


class BasePage:
    def __init__(self, driver):
        # Save the browser driver and set up a wait (up to 15 seconds) for elements
        # Showing use case of Explicit Wait with given timeout
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_SECONDS)

    def wait_and_click(self, locator):
        # Wait until the button/link is clickable, then click it
        # Showing use case of Explicit Wait
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def wait_and_type(self, locator, text):
        # Wait until the input is visible, clear it, then type the text
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def wait_for_element(self, locator):
        # Wait until an element exists on the page
        return self.wait.until(EC.presence_of_element_located(locator))

    def wait_until_page_contains(self, text):
        # Wait until the page shows this text somewhere
        xpath = "//*[contains(., '" + text + "')]"
        self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
