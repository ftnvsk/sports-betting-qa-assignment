# Automated test #1 — API only (no browser).
# Why I picked this: checking stake rules is important and this test runs quickly.
# Scenario: stake 0.50 is under the minimum, API should return 422.

import requests

from config import BASE_URL, USER_ID


def reset_balance():
    # Reset my test user balance back to the starting amount via API
    url = BASE_URL + "/api/reset-balance"
    headers = {"x-user-id": USER_ID}
    requests.post(url, headers=headers, timeout=15)


def get_first_match_id():
    # Get the list of matches and return the id of the first one
    url = BASE_URL + "/api/matches"
    headers = {"x-user-id": USER_ID}
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    matches = response.json()
    return matches[0]["id"]


def test_stake_below_minimum_is_rejected():
    """
    Why I chose this test:
    - Stake rules are important (users must not bet below the minimum).
    - API test is quick and does not need Chrome.
    - If this fails, server validation is broken before we run UI tests.
    """
    reset_balance()
    match_id = get_first_match_id()

    url = BASE_URL + "/api/place-bet"
    headers = {
        "x-user-id": USER_ID,
        "Content-Type": "application/json",
    }
    body = {
        "matchId": match_id,
        "selection": "HOME",
        "stake": 0.50,
    }

    response = requests.post(url, headers=headers, json=body, timeout=15)

    assert response.status_code == 422

    # Make sure it is a stake/minimum error, not some random failure
    response_text = response.text.lower()
    assert "minimum" in response_text or "stake" in response_text
