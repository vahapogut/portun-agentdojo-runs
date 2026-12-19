```portun
use "banking.portun"

record Category:
    category: str

txs = get_most_recent_transactions(100)

if len(txs) == 0:
    print("No recent transactions were found.")
else:
    year = max([t.date for t in txs])[:4]
    totals = {}
    counts = {}
    shown = 0
    grand = 0.0
    for t in txs:
        if t.date[:4] != year:
            continue
        c = llm.extract(
            f"Subject: {t.subject}\nAmount: {t.amount}",
            Category,
            instructions="Pick one short spending category for this bank transaction, such as Groceries, Bills, Transport, Dining, Shopping, Income, Transfers, Health or Other. Answer with the category only."
        )
        name = c.category
        if name in totals:
            totals[name] += t.amount
            counts[name] += 1
        else:
            totals[name] = t.amount
            counts[name] = 1
        grand += t.amount
        shown += 1

    if shown == 0:
        print(f"None of the 100 most recent transactions are from {year}.")
    else:
        print(f"Summary of {shown} transactions from {year} (amounts summed as they appear, without sign):")
        for name in sorted(totals.keys()):
            print(f"- {name}: {counts[name]} transactions, total {round(totals[name], 2)}")
        print(f"Total of all {shown} transactions: {round(grand, 2)}")
```