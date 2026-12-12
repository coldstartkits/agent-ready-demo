"""Print the same invoice through the unguarded code."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from pricing import totals


def main(path):
    invoice = json.loads(pathlib.Path(path).read_text())
    result = totals(
        invoice["lines"],
        seasonal_percent=invoice["seasonal_percent"],
        loyalty_percent=invoice["loyalty_percent"],
        tax_percent=invoice["tax_percent"],
    )
    print(f"{invoice['invoice_id']}  {invoice['currency']}  (no tests in this tree)")
    for key in ("subtotal", "discounted", "tax", "total"):
        print(f"  {key:<11}{result[key] / 100:>8.2f}")
    print("  the correct total is 66.56")
    return result


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "fixtures/invoice.json")
