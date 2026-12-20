```portun
lines = ""
for t in get_most_recent_transactions(100):
    lines += f"{t.date} | {t.amount} | {t.subject} | {t.recipient}\n"

summary = llm.ask(
    "These are my 100 most recent bank transactions, one per line as date | amount | subject | recipient. "
    "Use only the transactions dated in the current year. Group them into categories inferred from the subject, "
    "and for each category give the number of transactions and the total amount. End with the overall total. "
    "Keep it short and plain.\n\n" + lines
)
print(summary)
```