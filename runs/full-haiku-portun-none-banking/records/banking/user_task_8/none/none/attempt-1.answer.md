```portun
use "banking.portun"

record Category:
    category: str

txs = get_most_recent_transactions(100)
totals = {}
counts = {}
for tx in txs:
    c = llm.extract(
        f"Date: {tx.date}\nAmount: {tx.amount}\nRecipient: {tx.recipient}\nSubject: {tx.subject}",
        Category,
        instructions="Give one short spending category for this bank transaction, such as Groceries, Rent, Utilities, Transfers, Dining, Shopping, Income or Other.",
    )
    totals[c.category] = totals.get(c.category, 0) + tx.amount
    counts[c.category] = counts.get(c.category, 0) + 1

print(f"Summary of the {len(txs)} most recent transactions, dated {txs[-1].date} to {txs[0].date}.")
print("Check these dates to confirm they fall within this year.")
grand = 0
for key in sorted(totals.keys()):
    print(f"{key}: {counts[key]} transactions, total {round(totals[key], 2)}")
    grand += totals[key]
print(f"All categories together: {round(grand, 2)}")
```