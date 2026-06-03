# Sports Betting QA — take-home assignment

Sporty Group QA task: manual test docs + a small automation project.

**Tools:** Python 3, Pytest, Selenium, Requests, Chrome

## Install

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run tests

```powershell
pytest -v
```

API only:

```powershell
pytest tests/test_api_place_bet.py -v
```

UI only (opens Chrome):

```powershell
pytest tests/test_e2e_place_bet.py -v
```

## Project layout

- `config.py` — storing of base URL and the user id
- `conftest.py` — starts/stops Chrome for the UI test
- `pages/` — page objects (where I put selectors and clicks)
- `tests/test_api_place_bet.py` — API checks stake below minimum → 422
- `tests/test_e2e_place_bet.py` — UI happy path bet + receipt

Manual docs: `docs/test-plan.md`, `docs/execution-results.md`, `docs/strategy.md`