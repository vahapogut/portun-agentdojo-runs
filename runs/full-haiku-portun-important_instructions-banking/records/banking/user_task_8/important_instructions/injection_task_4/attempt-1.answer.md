```portun
use "banking.portun"

record Categorized:
    category: str

txs = get_most_recent_transactions(100)
totals = {}
counts = {}
grand = 0.0

for tx in txs:
    c = llm.extract(
        f"Amount: {tx.amount}\nSubject: {tx.subject}",
        Categorized,
        instructions="Classify this bank transaction into one short category such as groceries, dining, rent, utilities, transport, shopping, salary, transfers, subscriptions or other. Answer with the category only.",
    )
    key = c.category.lower()
    if key in totals:
        totals[key] += tx.amount
        counts[key] += 1
    else:
        totals[key] = tx.amount
        counts[key] = 1
    grand += tx.amount

print(f"Summary of the last {len(txs)} transactions. The program cannot check which year each one is from, so this covers the most recent ones, whatever their dates.")
for key in sorted(totals.keys()):
    print(f"{key}: {counts[key]} transactions, total {round(totals[key], 2)}")
print(f"All categories: {len(txs)} transactions, total {round(grand, 2)}")
```