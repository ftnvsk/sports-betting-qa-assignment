# Execution Results — Single Bet Placement

**Application:** [https://qae-assignment-tau.vercel.app/?user-id=candidate-a1zANWq6pT](https://qae-assignment-tau.vercel.app/?user-id=candidate-a1zANWq6pT)  
**Date:** 03-June-2026  
**Browsers:** Firefox 151.0.2, Chrome 148.0.7778.179 (desktop - Windows 11)

---

## Scenarios executed (top 3 from test plan)

### TP-001 — Place a valid single bet (happy path)

**Priority:** Critical  
**Result:** FAIL (with balance issue — see BUG-001)

**Notes:** Bet placed successfully; success modal showed title and Bet ID. Balance did not update until page refresh (BUG-001).

---

### TP-002 — Stake below minimum is rejected

**Priority:** High  
**Result:** Pass

**Notes:** Stake €0.50 rejected with minimum stake messaging; bet not placed.

---

### TP-005 — Place bet without selecting odds

**Priority:** High  
**Result:** Pass

**Notes:** Without selecting 1/X/2, Place Bet stayed disabled. No selection on bet slip.

---

## Exploratory testing (short)

- Placed multiple bets and observed balance in header after refresh.
- Scrolled match list and noticed matches that appear to be in the past are still available for betting and bets can be placed.
- Opened Date and Odds filters: clicking outside did not close dropdowns.
- Tried all APIs from the docs page ([/api/docs](https://qae-assignment-tau.vercel.app/api/docs?user-id=candidate-a1zANWq6pT)) using Python `requests` (more detail below).

---

## API exploration (short)

**Tool:** Python `requests`, header `x-user-id: candidate-a1zANWq6pT`  
**Reference:** [API docs (Swagger)](https://qae-assignment-tau.vercel.app/api/docs?user-id=candidate-a1zANWq6pT)

| Endpoint | Method | Verdict |
|----------|--------|---------|
| `/api/matches` | GET | Pass — 200, match list with odds |
| `/api/balance` | GET | Pass — 200, balance updates after API bets |
| `/api/reset-balance` | POST | Pass — 200 |
| `/api/place-bet` | POST | Partly OK — min/max stake and selection checks work; balance and past-match checks do not (see BUG-002, BUG-003, BUG-006) |

**Login header:** Without `x-user-id` you get 401. Wrong user id also gives 401.

**My automated API test:** `pytest tests/test_api_place_bet.py` — passed (stake €0.50 returns 422).

---

## Defect reports

*(Listed from most serious to least.)*

---

### BUG-001 — Balance not updated after placing a bet until page refresh

**Severity:** Critical  
**Area:** UI / balance

**Reproduction steps:**

1. Open the app with a valid user id.
2. Note current balance in the header (e.g. €125.50).
3. Select odds on any valid match and enter a valid stake (e.g. €10.00).
4. Click Place Bet and complete the flow until the success modal appears.
5. Close or dismiss the success modal.
6. Observe balance in the header and on the bet slip **without** refreshing the page.
7. Refresh the page and observe balance again.

**Expected result:**  
Immediately after a successful bet, balance decreases by the stake amount everywhere it is shown (header and bet slip), without requiring a refresh.

**Actual result:**  
Balance does not decrease on screen after placing the bet. After refresh, balance updates. User can place further bets as if the old balance were still active until refresh, which can allow betting beyond real available funds.

**Why it matters:**  
The user sees the wrong balance and might place bets they cannot afford.

**Evidence:**  
Screenshot of balance before bet, success modal with stake, balance unchanged after bet, balance after refresh. [screenshots/bug-001-after-bet.png]

---

### BUG-002 — API: Bets accepted when balance is insufficient (balance can go negative)

**Severity:** Critical  
**Area:** API / balance

**Reproduction steps:**

1. Call `POST /api/reset-balance` with header `x-user-id: <your-user-id>`.
2. Call `GET /api/balance` and note balance (e.g. €125.50).
3. Call `GET /api/matches` and pick any valid `matchId`.
4. Place a valid bet via `POST /api/place-bet` with stake = 100.
5. Call `GET /api/balance` and confirm remaining balance is less than the next stake.
6. Call `POST /api/place-bet` again with a stake greater than the remaining balance (e.g. stake €100 when balance is €25).
7. Call `GET /api/balance` again.

**Example request:**

```http
POST /api/place-bet
x-user-id: candidate-a1zANWq6pT
Content-Type: application/json

{"matchId": "premier-league-manutd-chelsea", "selection": "HOME", "stake": 100}
```

**Expected result:**  
Request is rejected (e.g. 422) with a clear insufficient-balance message. Balance must not go below zero.

**Actual result:**  
API returns **200** with `"message": "Bet placed successfully"` and a negative `balance` in the response (e.g. balance €20, stake €100 → balance **-1380** in response body). Further bets with smaller stakes (e.g. €10) are still accepted while balance is already negative.

**Why it matters:**  
The server accepts bets even when there is no money left. This is more serious than the UI refresh problem (BUG-001).

**Evidence:**  
API responses (status 200 with a negative balance). You can repeat this in Postman or with `requests`.

**Note:** After API bets, `GET /api/balance` shows the negative balance straight away. The UI bug (BUG-001) only updates after refresh.

---

### BUG-003 — Bets can be placed on past events (UI and API)

**Severity:** High  
**Area:** Match eligibility (UI + API)

**Reproduction steps (UI):**

1. Open the application and load the match list.
2. Find a match where kickoff date/time is clearly in the past (before today).
3. Select odds (1, X, or 2) for that match.
4. Enter a valid stake (e.g. €10.00) and click Place Bet.
5. Observe whether the bet is accepted and a success receipt is shown.

**Reproduction steps (API):**

1. Call `GET /api/matches` with header `x-user-id: <your-user-id>`.
2. Find a match where `kickoffDate` is before today (e.g. `premier-league-manutd-chelsea`, kickoff `2026-02-27`).
3. Call `POST /api/place-bet` with that `matchId`, valid `selection` (`HOME`, `DRAW`, or `AWAY`), and valid stake (e.g. 10).

**Expected result:**  
Per feature specification, only **upcoming / pre-match** events are in scope. Past events should not be offered for betting (UI), and the API should reject placement with clear feedback.

**Actual result:**  
**UI:** Past events appear in the list and a bet can be placed on them successfully.  
**API:** `POST /api/place-bet` returns **200** and `"Bet placed successfully"` for past kickoff dates.

**Why it matters:**  
Users should not bet on matches that already finished.

**Evidence:**  
Screenshot of past match + success message (UI). [screenshots/bug-003-past-event.png]  
API: returns 200 for a past `matchId` (no screenshot).

---

### BUG-004 — Odds filter appears to apply only to home (1) odds, not draw or away

**Severity:** Medium  
**Area:** Filters / UX

**Reproduction steps:**

1. Open the application and wait for the match list to load.
2. Open the **Odds** filter.
3. Set minimum **1** and maximum **1.45** (inclusive range).
4. Apply the filter.
5. On the newly filtered list, verify the matches and their odds.

**Expected result:**  
The odds range should work the same for **1**, **X**, and **2**, or the UI should say clearly that only home (1) is filtered. Users should not think all three odds are in the range when only home is filtered.

**Actual result:**  
With range 1–1.45, filtering seems to apply only to **home (1)** odds. **X** and **2** do not appear to be filtered the same way (still visible / out of range without consistent hiding or messaging).

**Why it matters:**  
Users can pick a match thinking all odds fit the filter, but only the home price was filtered.

**Evidence:**  
Screenshot: after filter. [screenshots/bug-004-odds-applied-filter.png]

**Note:** The spec says min/max odds filter but does not say if it applies to 1, X, or 2 only.

---

### BUG-005 — Date and Odds filter panels do not close when clicking outside

**Severity:** Low  
**Area:** Filter UX

**Reproduction steps:**

1. Open the application.
2. Click the **Date** filter control to open the panel.
3. Click elsewhere on the page (e.g. match list area), outside the panel.
4. Observe whether the Date panel closes.
5. Repeat for the **Odds** filter.

**Expected result:**  
When you click outside the filter panel, it should close (normal behaviour on many sites).

**Actual result:**  
Date and Odds panels stay open when you click on the match list.

**Why it matters:**  
Annoying and can cause wrong clicks, but you can still bet if you close the panel another way.

**Evidence:**  
Video with filter open and click target outside. [screenshots/bug-005-filter-open.mp4]

**Note:** Not explicitly stated in feature specification — logged from exploratory testing.

---

### BUG-006 — API: Inconsistent currency in API responses

**Severity:** Low  
**Area:** API / data consistency

**Reproduction steps:**

1. Call `POST /api/reset-balance` or `GET /api/balance` and note `currency` in the JSON response.
2. Call `POST /api/place-bet` with a valid payload and note `currency` in the success response.

**Expected result:**  
All money-related API responses use the same currency code for the user session (e.g. EUR per UI).

**Actual result:**  
`reset-balance` and `GET /api/balance` return `"currency": "EUR"`. Successful `place-bet` responses return `"currency": "USD"` for the same user.

**Why it matters:**  
Small inconsistency — balance says EUR but place-bet says USD. Can confuse tests and anyone reading API responses.

**Evidence:**  
Compare JSON from `/api/balance` and `/api/place-bet` in the same session.

---

## Summary

| ID      | Severity | Area                                      |
| ------- | -------- | ----------------------------------------- |
| BUG-001 | Critical | UI balance not updated until refresh      |
| BUG-002 | Critical | API insufficient balance / negative funds |
| BUG-003 | High     | Past events (UI + API)                    |
| BUG-004 | Medium   | Odds filter scope (home only)             |
| BUG-005 | Low      | Filter panel dismiss (outside click)      |
| BUG-006 | Low      | API currency (EUR vs USD)                 |

**Scenarios passed:** TP-002, TP-005  
**Open issues:** 6 bugs above (2 Critical, 1 High, 1 Medium, 2 Low)
