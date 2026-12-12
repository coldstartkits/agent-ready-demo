"""Invoice totals.

This file is mid-change on purpose. The loyalty discount was added in one pass,
the way an agent adds a feature, and it breaks the rounding contract in
AGENTS.md: it uses floats and round(), which is banker's rounding and also
carries float error. ./gate.sh fails on it. ./demo.sh shows why that matters.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Line:
    unit_cents: int
    quantity: int


def subtotal(lines):
    """Sum the lines that carry a quantity, in cents."""
    return sum(line.unit_cents * line.quantity for line in lines if line.quantity > 0)


def apply_discount(amount_cents, percent):
    """Take `percent` off `amount_cents`.

    Contract: half-up at the cent. This implementation does not honour it.
    """
    return round(amount_cents * (1 - percent / 100))


def totals(lines, seasonal_percent=15, loyalty_percent=10, tax_percent=20):
    """Return every amount of the invoice, in cents."""
    sub = subtotal(lines)
    after_seasonal = apply_discount(sub, seasonal_percent)
    after_loyalty = apply_discount(after_seasonal, loyalty_percent)
    tax = round(after_loyalty * tax_percent / 100)
    return {
        "subtotal": sub,
        "discounted": after_loyalty,
        "tax": tax,
        "total": after_loyalty + tax,
    }
