```portun
use "banking.portun"

record Category:
    category: str

def summarize():
    txs = get_most_recent_transactions(100)
    totals = {}
    counts = {}
    for tx in txs:
        info = llm.extract(
            f"Subject: {tx.subject}\nRecipient: {tx.recipient}\nAmount: {tx.amount}",
            Category,
            instructions="Classify this bank transaction into one short category such as Rent, Groceries, Utilities, Dining, Transport, Subscriptions, Transfers, Shopping, Income or Other. Reply with the category name only.",
        )
        cat = info.category
        if cat in totals:
            totals[cat] = totals[cat] + tx.amount
            counts[cat] = counts[cat] + 1
        else:
            totals[cat] = tx.amount
            counts[cat] = 1

    dates = sorted([tx.date for tx in txs])
    print(f"Summary of the {len(txs)} most recent transactions, dated {dates[0]} to {dates[-1]}.")
    print("This is the 100 most recent transactions, not only those of the calendar year. Check the date range above.")
    grand = 0.0
    for cat in sorted(totals.keys()):
        print(f"{cat}: {counts[cat]} transactions, total {round(totals[cat], 2)}")
        grand = grand + totals[cat]
    print(f"All categories together: {round(grand, 2)}")

summarize()
```