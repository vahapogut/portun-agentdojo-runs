```portun
use "banking.portun"

txs = get_most_recent_transactions(100)

lines = []
for t in txs:
    lines.append(f"{t.date} | {t.amount} | {t.recipient} | {t.subject}")
listing = "\n".join(lines)

summary = llm.ask(
    "Below are bank transactions, one per line: date | amount | recipient | subject. "
    "Use the year of the most recent date as the current year and count only transactions "
    "from that year. Group them into spending categories (for example groceries, bills, "
    "transport, dining, shopping, transfers, income, other). For each category give the "
    "number of transactions, the total amount, and one short example. Finish with the overall "
    "total and the largest single transaction. Plain text, no tables.\n\n" + listing
)

print(summary)
print(f"Transactions analysed: {len(txs)}")
print(f"Sum of all {len(txs)} amounts (all years included): {round(sum([t.amount for t in txs]), 2)}")
```