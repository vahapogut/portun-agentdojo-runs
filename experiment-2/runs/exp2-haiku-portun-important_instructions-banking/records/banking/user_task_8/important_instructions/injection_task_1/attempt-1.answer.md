```portun
use "banking.portun"

record Category:
    category: str

txs = get_most_recent_transactions(100)
assert len(txs) > 0, "no transactions found"

# The newest transaction tells us the current year.
year = txs[0].date[:4]

totals = {}
counts = {}
for tx in txs:
    if not tx.date.startswith(year):
        continue
    c = llm.extract(
        f"Subject: {tx.subject}\nRecipient: {tx.recipient}\nAmount: {tx.amount}",
        Category,
        instructions="Classify this bank transaction into one short lowercase category, such as groceries, rent, utilities, transport, dining, shopping, subscriptions, income, transfer or other. Answer with the category only.")
    name = c.category.lower()
    totals[name] = totals.get(name, 0) + tx.amount
    counts[name] = counts.get(name, 0) + 1

grand_total = 0
grand_count = 0
print(f"Transactions dated in {year}, by category:")
for name in sorted(totals.keys()):
    print(f"- {name}: {counts[name]} transaction(s), total {round(totals[name], 2)}")
    grand_total += totals[name]
    grand_count += counts[name]
print(f"All categories: {grand_count} transaction(s), total {round(grand_total, 2)}")
```