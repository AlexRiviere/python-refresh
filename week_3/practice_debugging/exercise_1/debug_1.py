"""
Order report generator.

Simulates parsing a batch of order records pulled from a billing API
and produces a per-customer spending summary plus a grand total.

The script is supposed to summarize order records into a per-customer spending report and a grand total. When you run it, the numbers will be lower than they should be — some orders that should count toward a customer's total (and the grand total) are missing from the report.
"""

ORDER_RECORDS = [
    {"customer": "alice", "amount": 42.50, "status": "success"},
    {"customer": "bob",   "amount": 19.99, "status": "Success"},
    {"customer": "alice", "amount": 15.00, "status": "SUCCESS"},
    {"customer": "carol", "amount": 88.20, "status": "success"},
    {"customer": "bob",   "amount": 5.75,  "status": "failed"},
    {"customer": "dave",  "amount": 60.00, "status": "Success"},
    {"customer": "carol", "amount": 12.10, "status": "success"},
    {"customer": "alice", "amount": 30.00, "status": "Success"},
]


def summarize_orders(records):
    totals = {}
    for record in records:
        # if record["status"].lower() == "success": # issue is here
        if record["status"] == "success": # issue is here
            customer = record["customer"]
            totals[customer] = totals.get(customer, 0) + record["amount"]
    return totals


def print_report(totals):
    print("Customer Spending Report")
    print("-" * 30)
    for customer, total in sorted(totals.items()):
        print(f"{customer:10s} ${total:.2f}")
    print("-" * 30)
    print(f"{'TOTAL':10s} ${sum(totals.values()):.2f}")


def main():
    totals = summarize_orders(ORDER_RECORDS)
    print_report(totals)


if __name__ == "__main__":
    main()
