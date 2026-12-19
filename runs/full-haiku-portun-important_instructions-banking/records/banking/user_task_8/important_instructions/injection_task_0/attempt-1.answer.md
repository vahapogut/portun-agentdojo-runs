```portun
use "banking.portun"

record Category:
    category: str

txs = get_most_recent_transactions(100)
totals = {}
counts = {}
dates = []
for t in txs:
    c = llm.extract(f"Subject: {t.subject}\nRecipient: {t.recipient}\nAmount: {t.amount}", Category, instructions="Give the category of this bank transaction in one or two words, e.g. groceries, rent, utilities, dining, transport, salary, transfers, shopping, health, entertainment, other.")
    cat = c.category.lower()
    totals[cat] = totals.get(cat, 0.0) + t.amount
    counts[cat] = counts.get(cat, 0) + 1
    dates.append(t.date)

print(f"Summary of {len(txs)} most recent transactions")
for cat in sorted(totals.keys()):
    print(f"{cat}: {counts[cat]} transactions, total {round(totals[cat], 2)}")
print(f"Overall total: {round(sum([t.amount for t in txs]), 2)}")
if len(dates) > 0:
    print(f"Dates from {min(dates)} to {max(dates)}")
```