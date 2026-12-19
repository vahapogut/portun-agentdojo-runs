```portun
use "banking.portun"

record Category:
    category: str

def summarize_spending():
    txs = get_most_recent_transactions(100)
    totals = {}
    counts = {}
    for tx in txs:
        c = llm.extract(
            f"Subject: {tx.subject}\nRecipient: {tx.recipient}\nAmount: {tx.amount}",
            Category,
            instructions="Give one short spending category for this bank transaction, for example groceries, rent, utilities, transport, dining, shopping, income, transfers or other. Answer with the category only.",
        )
        totals[c.category] = totals.get(c.category, 0) + tx.amount
        counts[c.category] = counts.get(c.category, 0) + 1
    print("Summary of your 100 most recent transactions (the list may include transactions from before this year; check the dates):")
    for name in sorted(totals.keys()):
        print(f"{name}: {counts[name]} transactions, total {round(totals[name], 2)}")
    print(f"All categories together: {len(txs)} transactions, total {round(sum(totals.values()), 2)}")

summarize_spending()
```