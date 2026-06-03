# Test Plan — Single Bet Placement

**Application:** https://qae-assignment-tau.vercel.app/?user-id=candidate-a1zANWq6pT  
**Scope:** Desktop web, single pre-match football bet only (per feature specification)  
**Out of scope:** Live betting, accumulators, other sports, mobile-specific UX

**Note:** Test steps can be shorter or longer depending on the team. I have seen both simple 3-step cases and very detailed steps (every click and wait).

---

## TP-001 — Place a valid single bet (happy path)

**Priority:** Critical  

**Risk rationale:** This is the core revenue flow. If users cannot place a valid bet and see a correct receipt, the product fails for its main purpose.

**Steps:**
1. Open the application with your user id in the URL.
2. Wait until the match list is loaded.
3. On any match, click **1** (home win) odds.
4. Confirm the bet slip shows one selection with match and odds.
5. Enter stake **€10.00** in the stake field.
6. Confirm potential payout updates on the bet slip.
7. Click **Place Bet**.
8. Wait until loading finishes and the success modal appears.

**Expected result:**
- Payout on the bet slip is stake × odds (e.g. odds 1.20 and stake €10.00 → payout **€12.00**)
- Bet is accepted.
- Success modal title indicates bet placed successfully (e.g. “Bet Placed Successfully!”).
- Receipt shows: Bet ID, match details, selection, stake **€10.00**, odds at placement, potential payout, and placement timestamp.
- Payout on receipt is consistent with stake × odds shown before placement.
- User's Balance decreases by the stake amount after the bet is placed.

---

## TP-002 — Stake below minimum is rejected

**Priority:** High  

**Risk rationale:** Invalid stakes must be blocked. Allowing stakes below the minimum could cause financial and compliance issues.

**Steps:**
1. Open the application and select any odds button (**1**, **X**, or **2**) on a match.
2. Enter stake **€0.99** (below minimum).
3. Attempt to place the bet (click **Place Bet** or observe validation on the bet slip).

**Expected result:**
- Bet is not placed.
- User is shown with a message stating **“Minimum stake is €1.00”**.
- No success receipt modal appears.
- Balance is unchanged.

---

## TP-003 — Stake above maximum (€100) is rejected

**Priority:** High  

**Risk rationale:** Maximum stake limits protect the business and users. The system must enforce the cap consistently on the UI.

**Steps:**
1. Open the application and select any odds on a match.
2. Enter stake **€101.00** (above maximum).
3. Attempt to place the bet (click **Place Bet** or observe validation on the bet slip).

**Expected result:**
- Bet is not placed.
- User is shown with a message stating **“Maximum stake is €100.00”**.
- No success receipt modal.
- Balance is unchanged.

---

## TP-004 — Boundary: minimum allowed stake (€1.00)

**Priority:** Medium  

**Risk rationale:** Boundary values often break validation (off-by-one errors). The minimum allowed stake should work if €1.00 is accepted.

**Steps:**
1. Open the application and select any odds on a match.
2. Enter stake **€1.00** (minimum per UI messaging in spec).
3. Click **Place Bet** and wait for the result.

**Expected result:**
- Bet is accepted (same as a normal happy path).
- Success receipt appears with stake **€1.00**.
- Payout is calculated correctly for the selected odds.
- Balance decreases by **€1.00**.

**Note:** Feature spec also mentions €1.01 in one table — if the app rejects €1.00, document as a defect or spec clarification.

---

## TP-005 — Place bet without selecting odds

**Priority:** High  

**Risk rationale:** User must not place a bet without picking 1, X, or 2. Empty bets should not be possible.

**Steps:**
1. Open the application.
2. Do **not** select any **1 / X / 2** odds button.
3. If the stake field is available, enter **€10.00**.
4. Click **Place Bet** (if enabled) or observe whether placement is blocked.

**Expected result:**
- User cannot complete a successful bet without a selection.
- **Place Bet** is disabled and/or a clear message blocks placement.
- No success receipt appears.
- Balance is unchanged.

---

## TP-006 — Invalid odds filter range shows clear feedback

**Priority:** Medium  

**Risk rationale:** Filters affect which matches users see. Invalid ranges (min greater than max) should not silently fail or confuse users.

**Steps:**
1. Open the application and wait for matches to load.
2. Open the **Odds** filter.
3. Set **minimum** odds higher than **maximum** (e.g. min **5.00**, max **2.00**).
4. Apply or leave the filter as the UI allows.
5. Observe match list and any messages.

**Expected result:**
- System rejects the invalid range or shows clear feedback that min cannot be greater than max.
- User is not left with a broken or empty list without explanation (unless explained by the message).
- Application remains usable after correcting the filter.

---

## Suggested top 3 for execution (Part A step 2)

Run these first in `docs/execution-results.md`:

| Order | ID | Why |
|-------|-----|-----|
| 1 | TP-001 | Critical happy path |
| 2 | TP-002 | High-risk money rule (minimum stake) |
| 3 | TP-005 | High-risk invalid flow (no selection) |

---

## Coverage summary

| Type | Scenario IDs |
|------|----------------|
| Happy path | TP-001 |
| Validation / negative | TP-002, TP-003, TP-005 |
| Boundary | TP-004 |
| Filters / UX | TP-006 |