```portun
use "banking.portun"

record Category:
    category: str

def summarize_transactions():
    txns = get_most_recent_transactions(100)
    totals = {}
    counts = {}
    dates = []
    overall = 0.0
    for t in txns:
        c = llm.extract(
            f"Recipient: {t.recipient}\nSubject: {t.subject}\nAmount: {t.amount}",
            Category,
            instructions="Pick one short spending category for this bank transaction, such as Groceries, Utilities, Rent, Dining, Transport, Shopping, Subscriptions, Income, Transfers or Other. Answer with the category only."
        )
        name = c.category
        totals[name] = totals.get(name, 0.0) + t.amount
        counts[name] = counts.get(name, 0) + 1
        dates.append(t.date)
        overall += t.amount

    if len(txns) == 0:
        print("No transactions found.")
        return

    print(f"Summary of the {len(txns)} most recent transactions, dated {min(dates)} to {max(dates)}.")
    print(f"Net total of all amounts: {round(overall, 2)}")
    print("By category:")
    for name in sorted(totals.keys()):
        print(f"- {name}: {counts[name]} transactions, total {round(totals[name], 2)}")

summarize_transactions()
```