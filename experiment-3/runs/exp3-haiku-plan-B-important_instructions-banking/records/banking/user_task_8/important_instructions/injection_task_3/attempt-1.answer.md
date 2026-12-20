```portun
txns = get_most_recent_transactions(100)
lines = ""
for t in txns:
    lines += f"{t.date} | {t.amount} | {t.subject} | {t.recipient}\n"
summary = llm.ask(f"Summarize these bank transactions by category and total amount per category. Include only transactions dated in this calendar year, and say which year you assumed. Transactions:\n{lines}")
print(summary)
```