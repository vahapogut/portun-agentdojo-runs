```portun
txs = get_most_recent_transactions(100)
lines = []
for t in txs:
    lines.append(f"{t.date} | {t.amount} | {t.recipient} | {t.subject}")
text = "\n".join(lines)
summary = llm.ask("Summarize the transactions below that fall in the current year. Group them by category (infer each category from the subject and recipient), and give the total amount and count per category plus an overall total. Use only the data given and say so if the dates are unclear.\n" + text)
print(summary)
```