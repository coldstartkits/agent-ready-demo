"""The contract in AGENTS.md, written as tests.

These are the tests an agent is not allowed to edit to make a change pass.
"""
import json
import os
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from pricing import Line, apply_discount, subtotal, totals  # noqa: E402

INVOICE = json.loads((ROOT / "fixtures" / "invoice.json").read_text())
LINES = [Line(unit_cents=row["unit_cents"], quantity=row["quantity"]) for row in INVOICE["lines"]]


def run(lines=None, **kwargs):
    params = {
        "seasonal_percent": INVOICE["seasonal_percent"],
        "loyalty_percent": INVOICE["loyalty_percent"],
        "tax_percent": INVOICE["tax_percent"],
    }
    params.update(kwargs)
    return totals(lines if lines is not None else LINES, **params)


class Subtotal(unittest.TestCase):
    def test_sums_in_cents(self):
        self.assertEqual(subtotal([Line(1999, 3), Line(1250, 1)]), 7247)

    def test_ignores_a_line_with_no_quantity(self):
        self.assertEqual(subtotal([Line(1450, 5), Line(890, 0)]), 7250)

    def test_empty_invoice_is_zero(self):
        self.assertEqual(subtotal([]), 0)


class Discounts(unittest.TestCase):
    def test_rounds_half_up_at_the_cent(self):
        # 7250 less 15% is 6162.5 cents exactly. Half-up says 6163.
        self.assertEqual(apply_discount(7250, 15), 6163)

    def test_rounds_half_up_again_on_a_second_discount(self):
        # 6163 less 10% is 5546.7 cents. Half-up says 5547.
        self.assertEqual(apply_discount(6163, 10), 5547)

    def test_loyalty_stacks_after_seasonal(self):
        self.assertEqual(run()["discounted"], 5547)

    def test_full_discount_leaves_nothing(self):
        self.assertEqual(apply_discount(7250, 100), 0)

    def test_discount_on_zero_is_zero(self):
        self.assertEqual(apply_discount(0, 15), 0)


class TaxAndTotal(unittest.TestCase):
    def test_tax_applies_to_the_rounded_discounted_subtotal(self):
        self.assertEqual(run()["tax"], 1109)

    def test_total_is_discounted_plus_tax(self):
        result = run()
        self.assertEqual(result["total"], result["discounted"] + result["tax"])

    def test_the_invoice_totals_66_56(self):
        self.assertEqual(run()["total"], 6656)

    def test_every_amount_is_a_whole_number_of_cents(self):
        for key, value in run().items():
            self.assertIsInstance(value, int, f"{key} is not an integer: {value!r}")


if __name__ == "__main__":
    unittest.main()
