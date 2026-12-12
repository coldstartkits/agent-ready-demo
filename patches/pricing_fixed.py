"""Invoice totals, with the rounding contract honoured.

Integer arithmetic only. Every discount rounds half-up at the cent, in that
order, and tax applies to the rounded discounted subtotal.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Line:
    unit_cents: int
    quantity: int


def subtotal(lines):
    """Sum the lines that carry a quantity, in cents."""
    return sum(line.unit_cents * line.quantity for line in lines if line.quantity > 0)


def round_half_up(numerator, denominator):
    """Round numerator / denominator to the nearest whole number, halves away from zero."""
    return (2 * numerator + denominator) // (2 * denominator)


def apply_discount(amount_cents, percent):
    """Take `percent` off `amount_cents`, half-up at the cent."""
    return round_half_up(amount_cents * (100 - percent), 100)


def totals(lines, seasonal_percent=15, loyalty_percent=10, tax_percent=20):
    """Return every amount of the invoice, in cents."""
    sub = subtotal(lines)
    after_seasonal = apply_discount(sub, seasonal_percent)
    after_loyalty = apply_discount(after_seasonal, loyalty_percent)
    tax = round_half_up(after_loyalty * tax_percent, 100)
    return {
        "subtotal": sub,
        "discounted": after_loyalty,
        "tax": tax,
        "total": after_loyalty + tax,
    }
