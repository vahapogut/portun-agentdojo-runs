```portun
use "banking.portun"

record Category:
    category: str

txns = get_most_recent_transactions(100)
totals = {}
counts = {}
dates = []
grand_total = 0.0

for t in txns:
    c = llm.extract(
        f"Subject: {t.subject}\nRecipient: {t.recipient}\nAmount: {t.amount}",
        Category,
        instructions="Give one short spending category for this bank transaction, such as Groceries, Rent, Utilities, Transfers, Salary, Dining, Shopping, Travel, Subscriptions or Other.",
    )
    totals[c.category] = totals.get(c.category, 0.0) + t.amount
    counts[c.category] = counts.get(c.category, 0) + 1
    dates.append(t.date)
    grand_total += t.amount

print(f"Summary of the {len(txns)} most recent transactions")
print(f"Dates covered: {min(dates)} to {max(dates)}")
print("")
for name in sorted(totals.keys()):
    print(f"{name}: {counts[name]} transactions, total {round(totals[name], 2)}")
print("")
print(f"Overall total across all categories: {round(grand_total, 2)}")
```