# Personal Expense Tracker

Single-user, browser-based expense tracker for CSEN 4317 (AI-Assisted Software Engineering Badge).
Python 3 + Flask + SQLite, with a plain HTML/CSS/JavaScript front end. **Fictitious data only.**

## Features (SRS FR-01 .. FR-12)

- Add, edit and delete expenses (amount, date, category, description)
- View, search and filter by category and/or date range
- Totals for a date range: combined, per calendar month, per category
- Monthly allowance with **Mindful** (warn) and **Strict** (reject with `Exceeding Input`) modes
- Exact money handling in integer cents; all validation on the server
- Data stored in a local SQLite file and kept across restarts

## Requirements

- Python 3.10 or newer
- A modern web browser

## Install

#open terminal via rightclick on requirements.txt and "open integrated terminal" then run the following


```bash
# from the project folder
python -m venv .venv

# activate it
#   macOS / Linux:   source .venv/bin/activate
#   Windows (PowerShell):  .venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt

```

## Run

```bash
python run.py
```

Open <http://127.0.0.1:5000>. Stop with `Ctrl+C`. To use another port: `PORT=5050 python run.py`
(PowerShell: `$env:PORT=5050; python run.py`).

The database is created automatically at `data/expenses.db`. Override the location with the
`EXPENSE_TRACKER_DB` environment variable.

Optional demo data (fictitious): `python seed_demo.py` (`--reset` starts from an empty database).

## Test

```bash
python -m pytest
```

The suite covers all required features, invalid input, boundary values around the spending limit,
persistence across restarts, Flask integration through HTTP, and a 1,000-record performance check.
The browser-based check is a manual walkthrough: see `docs/BROWSER_VERIFICATION.md`.

## Project layout

```
expense_tracker/
  __init__.py     app factory, JSON error handlers
  routes.py       HTTP controller (JSON API + page)
  services.py     use cases; each write is one atomic transaction
  rules.py        pure business rules (allowance, months) with Design-by-Contract checks
  money.py        integer-cent parsing/formatting
  validation.py   server-side input validation
  repository.py   all SQL (parameterized) + schema with CHECK constraints
  database.py     connections and transactions
  contracts.py    require()/ensure() helpers
  errors.py       application exceptions
  templates/, static/   the browser UI
tests/            pytest suite
docs/             architecture notes and browser verification checklist
```

## API summary

| Method | Path | Purpose |
|---|---|---|
| GET | `/api/expenses?category=&start=&end=` | list / filter |
| POST | `/api/expenses` | add |
| PUT/PATCH | `/api/expenses/<id>` | edit (omitted fields keep their value) |
| DELETE | `/api/expenses/<id>` | delete |
| GET | `/api/categories` | recorded categories |
| GET | `/api/totals?start=&end=&categories=a,b` | range, monthly and category totals |
| GET / PUT | `/api/settings` | allowance (`"allowance": "500.00"`) and `"mode": "mindful" \| "strict"` |
| GET | `/api/monthly-status` | spent / remaining / exceeded per month |

## Design decisions worth knowing

- **Allowance is a single monthly amount**, applied independently to each calendar month. No allowance
  set means no enforcement.
- **Strict Mode and edits (SRS FR-09/FR-10):** the edited expense is excluded from its month's total before
  the new amount is added. If a month is already over the limit, an edit that stays in the same month
  and does *not* raise the amount is still allowed, because it cannot make things worse.
- **Categories** are matched case-insensitively and reuse the first stored spelling.
- Amounts accept at most two decimals; extra digits are rejected rather than rounded.
