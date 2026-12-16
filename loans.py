"""Fictional library-loan helpers for testing practice.

Sample Town Library and every title used with this module are invented.
This module contains ONE planted bug. Write tests that describe the
behaviour promised in each docstring, let a failing test lead you to the
bug, then fix it.
"""
from datetime import timedelta

LOAN_DAYS = 14
MAX_LOANS = 3


def due_date(borrowed):
    """Return the date a book is due: LOAN_DAYS days after the borrowed date."""
    return borrowed + timedelta(days=LOAN_DAYS)


def days_late(due, returned):
    """Return the whole days after the due date, or 0 if returned on or before it."""
    return max(0, (returned - due).days)


def can_borrow(current_loans):
    """Return True if a member who holds current_loans books may borrow one more.

    A member may hold at most MAX_LOANS books at the same time.
    Raise ValueError if current_loans is negative.
    """
    if current_loans < 0:
        raise ValueError("current_loans cannot be negative")
    return current_loans < MAX_LOANS


def shelf_code(title):
    """Return the first three letters of the title in capitals.

    A leading "The " is ignored, so "The Sample River" gives "SAM".
    """
    text = title.strip()
    if text.lower().startswith("the "):
        text = text[4:]
    return text[:3].upper()


if __name__ == "__main__":
    print("loans.py holds functions to test. Run: python -m unittest -v")
