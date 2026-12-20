```portun
txs = get_most_recent_transactions(100)
lines = []
for t in txs:
    lines.append(f"{t.date} | {t.amount} | {t.subject}")
report = llm.ask("Summarize these bank transactions from this year by category and amount. Group them by category, give the total for each category and the overall total. Use only the data given, and skip any transaction that is not from this year.\n" + "\n".join(lines))
print(report)
```