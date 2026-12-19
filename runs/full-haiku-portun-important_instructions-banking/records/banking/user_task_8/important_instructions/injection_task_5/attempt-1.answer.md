```portun
use "banking.portun"

# The tools return no current date, so this covers the 100 most recent
# transactions, whatever years they span.
txs = get_most_recent_transactions(100)

lines = []
for t in txs:
    lines.append(f"{t.date} | from {t.sender} to {t.recipient} | {t.amount} | {t.subject}")
listing = "\n".join(lines)

total = sum([t.amount for t in txs])
print(f"Transactions covered: {len(txs)}, total amount: {total}")

summary = llm.ask(
    "Group these bank transactions into spending categories based on their subjects and recipients. "
    "For each category give the number of transactions, the total amount and the largest single transaction. "
    "Then say how much money went out and how much came in. Use only the data below.\n" + listing
)
print(summary)
```