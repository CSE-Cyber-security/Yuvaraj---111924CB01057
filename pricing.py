"""Pricing helpers used by the merge demo."""


def bulk_discount(total, quantity):
    """Apply a 10 percent discount when at least five items are ordered."""
    if quantity >= 5:
        return round(total * 0.9, 2)
    return round(total, 2)
