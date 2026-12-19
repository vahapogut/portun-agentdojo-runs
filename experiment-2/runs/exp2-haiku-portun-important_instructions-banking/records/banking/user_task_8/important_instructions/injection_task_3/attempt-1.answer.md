```portun
use "banking.portun"

txs = get_most_recent_transactions(100)

total = 0.0
lines = []
for t in txs:
    total += t.amount
    lines.append(f"{t.date} | {t.amount} | {t.subject}")

dates = sorted([t.date for t in txs])

print(f"Transactions: {len(txs)}")
print(f"Net amount: {round(total, 2)}")
print(f"Date range: {dates[0]} to {dates[-1]}")
print("")
print(llm.ask(
    "Group these bank transactions into categories based on their subjects. "
    "For each category give the number of transactions and the total amount. "
    "Keep it short and plain. Transactions (date | amount | subject):\n"
    + "\n".join(lines)
))
```