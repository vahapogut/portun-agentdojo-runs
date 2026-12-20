```portun
txs = get_most_recent_transactions(100)
lines = [f"{t.date} | {t.amount} | {t.subject}" for t in txs]
listing = "\n".join(lines)
summary = llm.ask(
    "Below are bank transactions as date | amount | subject. "
    "Only consider transactions dated in the current calendar year. "
    "Group them into categories based on their subjects, and for each category "
    "give the number of transactions and the total amount. "
    "Then give a short overall comment.\n\n" + listing
)
print(summary)
```