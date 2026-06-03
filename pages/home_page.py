# Steps on the main page (matches + bet slip).
# Locators below are from Chrome F12 inspect — might need updating if the UI changes.

from selenium.webdriver.common.by import By

from config import APP_URL
from pages.base_page import BasePage

# --- Match list (left side) ---
MATCH_SECTION = (By.ID, "match-section")
MATCH_LIST_COUNT = (By.ID, "match-list-count")
MATCH_LIST = (By.ID, "match-list")
MATCH_CARD = (By.CSS_SELECTOR, "#match-list .matchCard")


# Maps 1 / X / 2 (or HOME / DRAW / AWAY) to the end of the button id (...-home, ...-draw, ...-away)
OUTCOME_SUFFIX = {
    "1": "home",
    "X": "draw",
    "2": "away",
    "HOME": "home",
    "DRAW": "draw",
    "AWAY": "away",
}

# --- Bet slip (right side) ---
BET_SLIP_SECTION = (By.CSS_SELECTOR, ".betSlipContent")
STAKE_INPUT_BOX = (By.ID, "bet-slip-stake-input")
PLACE_BET_BUTTON = (By.XPATH, '//*[@id="bet-slip-place-bet"]')


class HomePage(BasePage):
    def go_to_app(self):
        # Open the betting site in the browser (includes user id in the URL)
        self.driver.get(APP_URL)

    def wait_for_page_to_load(self):
        # Wait for the page to load — check a few main elements are there
        self.wait_for_element(MATCH_SECTION)
        self.wait_for_element(MATCH_LIST_COUNT)
        self.wait_for_element(MATCH_LIST)
        self.wait_for_element(MATCH_CARD)

    def click_odds_on_first_match(self, outcome):
        self.wait_for_page_to_load()
        # Click home (1), draw (X), or away (2) on the first match card
        key = str(outcome).upper()
        suffix = OUTCOME_SUFFIX.get(key)
        if suffix is None:
            raise ValueError("outcome must be 1, X, 2, HOME, DRAW, or AWAY")

        locator = (
            By.CSS_SELECTOR,
            "#match-list .matchCard:first-child .oddsGrid button[id$='-" + suffix + "']",
        )
        self.wait_and_click(locator)

    def wait_for_bet_slip_to_load(self):
        # Wait for the bet slip to load by checking for the presence of the bet slip section
        self.wait_for_element(BET_SLIP_SECTION)

    def type_stake(self, amount):
        # Enter the stake amount in euros on the bet slip
        self.wait_for_bet_slip_to_load()
        self.wait_and_type(STAKE_INPUT_BOX, str(amount))

    def click_place_bet(self):
        # Click the Place Bet button to submit the bet
        self.wait_and_click(PLACE_BET_BUTTON)
