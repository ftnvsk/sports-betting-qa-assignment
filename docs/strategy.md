# Test Strategy — What to Automate and What Stays Manual

**Application:** https://qae-assignment-tau.vercel.app/?user-id=candidate-a1zANWq6pT

---

## Why I automated these two tests

### 1. API — stake below minimum (`tests/test_api_place_bet.py`)

- The rule “minimum stake €1.00” is important for money safety.
- This test is fast: no browser, no Chrome driver, runs in a few seconds.
- If the API returns the wrong status code, we know the server check is broken before spending time on UI tests.
- Easy to repeat in CI on every code change.

### 2. E2E — place a bet and see receipt (`tests/test_e2e_place_bet.py`)

- Placing a bet is the main thing a user does on the site.
- Only a real browser shows that buttons, bet slip, and success modal work together.
- I check the success title and that the bet id starts with `#B-` (basic receipt check).
- I reset balance with the API before the test so the test is not blocked by low balance.

I did **not** automate payout math on the slip or balance after bet — the UI balance bug (BUG-001) would make that test fail for the wrong reason. Those are better as manual checks for now.

---

## What I kept manual

- Filters (date, odds)
- Past matches
- Balance after bet in the UI
- Max stake €101 and boundary €1.00
- Exploratory testing
- Full receipt fields (extra labels on the modal)

---

## Ideas if the team grows (scale)

1. **More API tests in CI** — insufficient balance (BUG-002), past match rejected, max stake 101 → 422. Same style as the current API test; still no browser.
2. **Tag tests** — e.g. `@pytest.mark.smoke` for happy path, `@pytest.mark.regression` for full suite; run smoke on every deploy.
3. **Shared test data** — one helper to reset balance and pick a match id (already partly done); avoids copy-paste in every test file.

---

## Summary

Automate the rules that are stable and fast on the API; automate one full happy path in the browser. Keep filters, edge cases, and visual bugs in manual + exploratory testing until the product and specs are clearer.
