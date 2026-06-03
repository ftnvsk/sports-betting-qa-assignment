# Pytest uses this file for shared setup.
# I needed this so the UI test gets a Chrome browser without opening it manually every time.

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from config import APP_URL


@pytest.fixture
def driver():
    # Open Chrome before the UI test, pass it to the test, then close Chrome after
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    service = Service(ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service, options=options)
    browser.get(APP_URL)

    yield browser

    browser.quit()
