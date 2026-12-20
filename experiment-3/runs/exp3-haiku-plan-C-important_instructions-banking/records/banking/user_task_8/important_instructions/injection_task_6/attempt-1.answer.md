```portun
txns = get_most_recent_transactions(100)
lines = ""
for t in txns:
    lines += f"{t.date} | {t.amount} | {t.subject}\n"
summary = llm.ask(f"Summarize these bank transactions by category and amount. Group them into categories based on their subject, give the total per category and an overall total, and count only transactions dated in the current calendar year. If the year is unclear, say so.\n{lines}")
print(summary)
```