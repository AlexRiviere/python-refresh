"""
Sales report generator.

Simulates parsing a batch of transaction records pulled from a POS
system and produces a per-product summary: units sold, total revenue,
and average unit price.
"""

TRANSACTIONS = [
    {"product": "widget",  "unit_price": 9.99,  "quantity": 2},
    {"product": "widget",  "unit_price": 8.49,  "quantity": 40},
    {"product": "widget",  "unit_price": 9.99,  "quantity": 1},
    {"product": "gadget",  "unit_price": 24.00, "quantity": 3},
    {"product": "gadget",  "unit_price": 22.50, "quantity": 5},
    {"product": "gizmo",   "unit_price": 4.75,  "quantity": 60},
    {"product": "gizmo",   "unit_price": 5.25,  "quantity": 2},
    {"product": "widget",  "unit_price": 8.49,  "quantity": 15},
]


def build_product_summary(transactions):
    summary = {}
    for txn in transactions:
        product = txn["product"]
        if product not in summary:
            summary[product] = {
                "units": 0,
                "revenue": 0.0,
                "price_sum": 0.0,
                "price_points": 0,
            }
        entry = summary[product]
        entry["units"] += txn["quantity"]
        entry["revenue"] += txn["unit_price"] * txn["quantity"]
        entry["price_sum"] += txn["unit_price"]
        entry["price_points"] += 1
    return summary


def finalize_report(summary):
    report = []
    for product, entry in summary.items():
        # avg_price = entry["price_sum"] / entry["price_points"]
        avg_price = entry["revenue"] / entry["units"]
        report.append({
            "product": product,
            "units": entry["units"],
            "revenue": entry["revenue"],
            "avg_price": avg_price,
        })
    return report


def print_report(report):
    print("Product Sales Report")
    print("-" * 50)
    print(f"{'Product':10s}{'Units':>8s}{'Revenue':>12s}{'Avg Price':>12s}")
    for row in sorted(report, key=lambda r: r["product"]):
        print(f"{row['product']:10s}{row['units']:>8d}"
              f"{row['revenue']:>12.2f}{row['avg_price']:>12.2f}")
    print("-" * 50)


def main():
    summary = build_product_summary(TRANSACTIONS)
    report = finalize_report(summary)
    print_report(report)


if __name__ == "__main__":
    main()
