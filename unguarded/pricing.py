"""Invoice totals, the way this code looked before anyone thought about agents.

No rules file, no tests, no gate. Discounts are taken off the subtotal in
parallel rather than stacked, and everything is float arithmetic.
"""


def subtotal(lines):
    return sum(row["unit_cents"] * row["quantity"] for row in lines)


def totals(lines, seasonal_percent=15, loyalty_percent=10, tax_percent=20):
    sub = subtotal(lines)
    after_discounts = round(sub * (1 - seasonal_percent / 100 - loyalty_percent / 100))
    tax = round(after_discounts * tax_percent / 100)
    return {
        "subtotal": sub,
        "discounted": after_discounts,
        "tax": tax,
        "total": after_discounts + tax,
    }
