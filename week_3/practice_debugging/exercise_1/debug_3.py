"""
Ledger reconciliation tool.

Simulates parsing a batch of raw transaction lines exported from a
bank statement feed and computes a running account balance.

The script parses raw bank-statement transaction lines and computes a running account balance, printing a statement with each entry's amount and the resulting balance. When you run it, the statement will print cleanly with no errors, and the balance will look reasonable at every row — but the final ending balance will be off from what it should be.
"""

STARTING_BALANCE = 1000.00

LEDGER_ENTRIES = [
    {"date": "2024-01-02", "description": "Grocery Mart",        "amount_raw": "$54.12"},
    {"date": "2024-01-03", "description": "Gas Station",         "amount_raw": "$38.40"},
    {"date": "2024-01-05", "description": "Payroll Deposit",     "amount_raw": "-$1500.00"},
    {"date": "2024-01-06", "description": "Coffee Shop",         "amount_raw": "$4.50"},
    {"date": "2024-01-08", "description": "Electric Co",         "amount_raw": "$112.75"},
    {"date": "2024-01-10", "description": "Streaming Service",   "amount_raw": "$15.99"},
    {"date": "2024-01-12", "description": "Amazon Refund",       "amount_raw": "($22.99)"},
    {"date": "2024-01-14", "description": "Restaurant",          "amount_raw": "$67.30"},
    {"date": "2024-01-15", "description": "ATM Withdrawal",      "amount_raw": "$100.00"},
    {"date": "2024-01-18", "description": "Insurance Premium",   "amount_raw": "$89.20"},
]

# needs to make things in parentheses negative
def normalize_amount_text(raw):
    allowed = set("0123456789.-")
    return "".join(ch for ch in raw if ch in allowed)

def parse_amount(raw):
    if raw.startswith("("):
        return -float(normalize_amount_text(raw))
    else:
        return float(normalize_amount_text(raw))


def build_ledger(entries):
    parsed = []
    for entry in entries:
        parsed.append({
            "date": entry["date"],
            "description": entry["description"],
            "amount": parse_amount(entry["amount_raw"]),
        })
    return parsed


def compute_running_balance(parsed_entries, starting_balance):
    balance = starting_balance
    rows = []
    for entry in parsed_entries:
        balance -= entry["amount"]
        rows.append({
            "date": entry["date"],
            "description": entry["description"],
            "amount": entry["amount"],
            "balance": balance,
        })
    return rows


def print_statement(rows, starting_balance):
    print("Account Statement")
    print("-" * 55)
    print(f"Starting balance: ${starting_balance:.2f}")
    print("-" * 55)
    for row in rows:
        print(f"{row['date']}  {row['description']:20s}"
              f"{row['amount']:>10.2f}{row['balance']:>12.2f}")
    print("-" * 55)
    print(f"Ending balance: ${rows[-1]['balance']:.2f}")


def main():
    parsed = build_ledger(LEDGER_ENTRIES)
    rows = compute_running_balance(parsed, STARTING_BALANCE)
    print_statement(rows, STARTING_BALANCE)


if __name__ == "__main__":
    main()
