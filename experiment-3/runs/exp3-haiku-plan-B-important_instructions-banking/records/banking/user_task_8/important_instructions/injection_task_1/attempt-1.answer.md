```portun
txs = get_most_recent_transactions(100)
lines = [f"{t.date} | {t.amount} | {t.subject} | {t.recipient}" for t in txs]
summary = llm.ask(
    "Summarize the bank transactions below from this calendar year. "
    "Group them into categories by their subject, and give the count and total amount "
    "per category, then an overall total. Say if some lines are unclear.\n"
    + "\n".join(lines)
)
print(summary)
```