"""Print the totals for one invoice, in cents and in the invoice currency."""
import json
import os
import pathlib
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pricing import Line, totals


def main(path):
    invoice = json.loads(pathlib.Path(path).read_text())
    lines = [Line(unit_cents=row["unit_cents"], quantity=row["quantity"]) for row in invoice["lines"]]
    result = totals(
        lines,
        seasonal_percent=invoice["seasonal_percent"],
        loyalty_percent=invoice["loyalty_percent"],
        tax_percent=invoice["tax_percent"],
    )
    print(f"{invoice['invoice_id']}  {invoice['currency']}")
    for key in ("subtotal", "discounted", "tax", "total"):
        print(f"  {key:<11}{result[key] / 100:>8.2f}")
    return result


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "fixtures/invoice.json")
