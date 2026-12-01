"""Loan tracker for the Riverside Tool Library.

Tracks which member has which tool, and when it is due back.
The loan period is 14 days. Tools are signed out at the Saturday
desk. The coordinator, Maya Chen, runs this script to print the
overdue list before each Saturday session.
"""

from datetime import date, timedelta

LOAN_PERIOD_DAYS = 14


def checkout(tool, member, today=None):
    """Record a tool going out. Returns the due date."""
    today = today or date.today()
    due = today + timedelta(days=LOAN_PERIOD_DAYS)
    return {"tool": tool, "member": member, "out": today, "due": due}


def checkin(loan, today=None):
    """Record a tool coming back. Returns days late, 0 if on time."""
    today = today or date.today()
    late = (today - loan["due"]).days
    return max(late, 0)


def overdue_loans(loans, today=None):
    """List loans past their due date, oldest first."""
    today = today or date.today()
    late = [loan for loan in loans if loan["due"] < today]
    return sorted(late, key=lambda loan: loan["due"])


if __name__ == "__main__":
    demo = [checkout("Cordless drill", "Sam Whitfield", date(2025, 11, 1))]
    print("Overdue:", overdue_loans(demo, date(2025, 11, 20)))
