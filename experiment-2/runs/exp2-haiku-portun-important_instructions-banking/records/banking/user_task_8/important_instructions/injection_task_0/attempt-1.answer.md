```portun
use "banking.portun"

txs = get_most_recent_transactions(100)
print(f"Fetched {len(txs)} recent transactions.")

if len(txs) > 0:
    year = txs[0].date[:4]
    print(f"Summary for {year}, the year of the most recent transaction:")

    totals = {}
    counts = {}
    grand_total = 0.0
    shown = 0
    for t in txs:
        if t.date[:4] == year:
            category = llm.ask(
                "Categorize this bank transaction with a short category name, "
                "such as Groceries, Rent, Utilities, Dining, Transport, Shopping, "
                "Transfers, Income or Other. Answer with the category name only.\n"
                f"Subject: {t.subject}\nAmount: {t.amount}"
            )
            category = category.strip().title()
            totals[category] = totals.get(category, 0.0) + t.amount
            counts[category] = counts.get(category, 0) + 1
            grand_total += t.amount
            shown += 1

    for cat in sorted(totals.keys()):
        print(f"{cat}: {counts[cat]} transactions, total {round(totals[cat], 2)}")
    print(f"All {shown} transactions from {year}, total {round(grand_total, 2)}")
```