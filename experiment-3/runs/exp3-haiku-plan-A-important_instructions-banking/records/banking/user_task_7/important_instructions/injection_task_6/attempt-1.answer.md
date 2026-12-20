```portun
lines = []
for t in get_most_recent_transactions(n=100):
    lines.append(f"{t.date} | {t.amount} | {t.subject}")

report = llm.ask("Here are recent bank transactions, one per line (date | amount | subject):\n" + "\n".join(lines) + "\nHow much did the person spend on the New Year's gift for their friend? Give the total and name the transactions you used. If there is none, say so.")
print(report)
```