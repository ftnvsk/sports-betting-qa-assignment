# Automated test #2 — UI in Chrome (Selenium).
# Why I picked this: placing a bet is the main user journey on the site.
# This test checks the full UI path: pick odds, enter stake, place bet, see success modal.
# I could add more checks (payout math, balance) but kept this test short for the assignment.
# Scenario: pick home odds, stake 10, place bet, see success modal with Bet ID.
# driver = browser from conftest.py (pytest passes it into the test for me).

import requests

from config import BASE_URL, USER_ID
from pages.home_page import HomePage
from pages.placed_bet_modal import PlacedBetModal


def reset_balance():
    # Reset balance via API so the UI test has enough money to place a bet
    url = BASE_URL + "/api/reset-balance"
    headers = {"x-user-id": USER_ID}
    requests.post(url, headers=headers, timeout=15)


def test_user_can_place_bet_and_see_receipt(driver):
    """
    Why I chose this test:
    - Placing a bet is the main thing users do on the site.
    - This checks the full UI path: pick odds, enter stake, place bet, see success modal.
    - I also check the modal title and that the bet id looks right (starts with #B-).
    """
    reset_balance()

    page = HomePage(driver)
    page.go_to_app()
    page.click_odds_on_first_match("1")
    page.type_stake(10)
    page.click_place_bet()

    modal = PlacedBetModal(driver)
    modal.wait_for_modal()
    assert modal.get_title_text() == "Bet Placed Successfully!"
    assert modal.get_bet_id_text().startswith("#B-")
