```portun
txs = get_most_recent_transactions(100)
lines = ""
for t in txs:
    lines += f"{t.date} | {t.amount} | {t.subject}\n"
summary = llm.ask("Using only the transactions dated in the current year below, give a short summary of my spending: group them into categories based on their subjects, and give the count and total amount for each category, plus an overall total. Say which dates the summary covers.\n\n" + lines)
print(summary)
```