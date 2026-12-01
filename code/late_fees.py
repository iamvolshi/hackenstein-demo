"""Late fees for the Riverside Tool Library.

The late fee is $1 per day for an overdue tool. The fee stops
at $10 per tool. The fee is waived when the member calls before
the due date and nobody else has reserved the tool. The rules
are written up in handbook/borrowing-rules.md.
"""

LATE_FEE_PER_DAY = 1
LATE_FEE_CAP = 10


def late_fee(days_late, called_ahead=False, reserved=False):
    """Fee in dollars for a tool returned days_late days overdue."""
    if days_late <= 0:
        return 0
    if called_ahead and not reserved:
        return 0
    return min(days_late * LATE_FEE_PER_DAY, LATE_FEE_CAP)


if __name__ == "__main__":
    print("3 days late:", late_fee(3))
    print("20 days late:", late_fee(20))
    print("3 days late, called ahead:", late_fee(3, called_ahead=True))
