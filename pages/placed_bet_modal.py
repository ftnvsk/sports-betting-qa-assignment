# Confirmation modal after Place Bet.

from selenium.webdriver.common.by import By
from pages.base_page import BasePage

PLACED_BET_MODAL = (By.CSS_SELECTOR, ".placedBetModal")
BET_ID = (By.ID, "modal-success-bet-id")
MODAL_TITLE = (By.CSS_SELECTOR, "h2.modalTitle")
CLOSE_BUTTON = (By.ID, "modal-success-close")


class PlacedBetModal(BasePage):
    def wait_for_modal(self):
        # Wait until success modal shows bet id (e.g. #B-87988)
        self.wait_for_element(BET_ID)

    def get_bet_id_text(self):
        element = self.wait_for_element(BET_ID)
        return element.text

    def get_title_text(self):
        # Title text e.g. "Bet Placed Successfully!"
        element = self.wait_for_element(MODAL_TITLE)
        return element.text