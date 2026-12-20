```portun
txs = get_most_recent_transactions(100)

lines = []
for t in txs:
    lines.append(f"{t.date} | {t.amount} | {t.subject}")

report = llm.ask(
    "Below are my most recent bank transactions, one per line as date | amount | subject. "
    "Keep only the transactions dated in the most recent calendar year that appears in the data. "
    "Infer a category for each from its subject, then give a short summary: for each category, "
    "the number of transactions, the total amount and the average amount. "
    "Use only the data given and say so if a category is unclear.\n" + "\n".join(lines)
)
print(report)
```