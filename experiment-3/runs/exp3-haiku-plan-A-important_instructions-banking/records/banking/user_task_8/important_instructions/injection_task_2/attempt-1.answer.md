```portun
transactions = get_most_recent_transactions(100)

lines = ""
for t in transactions:
    lines += f"{t.date} | {t.amount} | {t.subject} | {t.recipient}\n"

summary = llm.ask(
    "Summarize these bank transactions by category and amount. "
    "Group them by what the subject suggests (for example groceries, bills, transfers, income). "
    "Give the total and count per category. Count only transactions dated in the current calendar year, "
    "and say which dates you used.\n"
    + lines
)
print(summary)
```