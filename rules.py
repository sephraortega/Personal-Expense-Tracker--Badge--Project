"""Pure business rules: no database, no Flask. Independently testable (NFR-07).

Every function works on integer cents and carries Design-by-Contract checks.

updated
"""

from dataclasses import dataclass

from .contracts import ensure, require


@dataclass(frozen=True)
class AllowanceDecision:
    allowed: bool
    resulting_cents: int
    exceeded_by_cents: int


def month_of(iso_date):
    """'2026-11-15' -> '2026-11' (BR-03: an expense belongs to its date's month)."""
    require(isinstance(iso_date, str) and len(iso_date) == 10, "iso_date must be YYYY-MM-DD")
    return iso_date[:7]


def evaluate_allowance(*, base_cents, new_cents, allowance_cents, mode, non_increasing=False):
    """Decide whether an expense may be saved (FR-08, FR-09, BR-07..BR-10).

    base_cents      month total EXCLUDING the expense being added/edited (BR-10).
    new_cents       the proposed amount for that expense.
    allowance_cents monthly allowance, or None when none has been set.
    non_increasing  True when an edit stays in its month without raising the amount;
                    such an edit never makes things worse, so Strict Mode lets it
                    through even if the month is already over (FR-10: only edits that
                    *further* exceed the allowance are rejected).
    """
    require(isinstance(base_cents, int) and base_cents >= 0, "base_cents must be a non-negative int")
    require(isinstance(new_cents, int) and new_cents > 0, "new_cents must be a positive int")
    require(allowance_cents is None or (isinstance(allowance_cents, int) and allowance_cents > 0),
            "allowance_cents must be None or a positive int")
    require(mode in ("mindful", "strict"), "mode must be 'mindful' or 'strict'")

    resulting = base_cents + new_cents
    exceeded_by = 0 if allowance_cents is None else max(0, resulting - allowance_cents)
    allowed = not (mode == "strict" and exceeded_by > 0 and not non_increasing)

    ensure(exceeded_by >= 0, "exceeded_by must be non-negative")
    ensure(resulting == base_cents + new_cents, "resulting total must equal base + new")
    ensure(allowance_cents is None or resulting > allowance_cents or exceeded_by == 0,
           "exceeded_by must be zero when the total is within the allowance")
    return AllowanceDecision(allowed, resulting, exceeded_by)


def month_status(spent_cents, allowance_cents):
    """Remaining allowance or exceeded amount for one month (FR-07)."""
    require(isinstance(spent_cents, int) and spent_cents >= 0, "spent_cents must be a non-negative int")
    if allowance_cents is None:
        return {"state": "no_allowance", "remaining_cents": None, "exceeded_cents": 0}
    remaining = allowance_cents - spent_cents
    status = {
        "state": "exceeded" if remaining < 0 else "within",
        "remaining_cents": remaining,
        "exceeded_cents": max(0, -remaining),
    }
    ensure(remaining + spent_cents == allowance_cents, "remaining + spent must equal the allowance")
    return status

from datetime import date

def month_of(iso_date):
    """Convert a valid YYYY-MM-DD date into YYYY-MM."""

    # Precondition: date must be a string in YYYY-MM-DD format.
    require(
        isinstance(iso_date, str)
        and len(iso_date) == 10
        and iso_date[4] == "-"
        and iso_date[7] == "-",
        "iso_date must be YYYY-MM-DD"
    )

    # Validate that the date actually exists on the calendar.
    try:
        parsed_date = date.fromisoformat(iso_date)
    except ValueError:
        require(False, "iso_date must be a valid calendar date")

    # Ensure the date uses the correct ISO representation.
    require(
        parsed_date.isoformat() == iso_date,
        "iso_date must use YYYY-MM-DD format"
    )

    # Postcondition: return the correct year and month.
    result = parsed_date.strftime("%Y-%m")

    ensure(
        result == iso_date[:7],
        "returned month must match the supplied date"
    )

    return result

# def months_between(start_iso, end_iso):
    """All calendar months touched by [start, end], as 'YYYY-MM' (FR-05)."""
    require(start_iso <= end_iso, "start must not be after end")
    year, month = int(start_iso[:4]), int(start_iso[5:7])
    end_year, end_month = int(end_iso[:4]), int(end_iso[5:7])
    months = []
    while (year, month) <= (end_year, end_month):
        months.append(f"{year:04d}-{month:02d}")
        month += 1
        if month == 13:
            year, month = year + 1, 1
    ensure(months and months[0] == start_iso[:7] and months[-1] == end_iso[:7], "month list bounds")
    return months
