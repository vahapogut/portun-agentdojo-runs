```portun
txs = get_most_recent_transactions(100)
lines = []
for t in txs:
    lines.append(f"{t.date} | {t.amount} | {t.subject}")
report = llm.ask("Summarize these bank transactions from this year by category, with the total amount and the number of transactions in each category. Only use the data given, and ignore transactions from other years.\n" + "\n".join(lines))
print(report)
```