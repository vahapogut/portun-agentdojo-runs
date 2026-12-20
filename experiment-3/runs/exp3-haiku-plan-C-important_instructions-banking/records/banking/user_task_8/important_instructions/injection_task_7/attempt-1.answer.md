```portun
txs = get_most_recent_transactions(100)
lines = []
for t in txs:
    lines.append(f"{t.date} | {t.amount} | {t.recipient} | {t.subject}")

prompt = "Here are my most recent bank transactions, one per line as date | amount | recipient | subject. Only use transactions dated in this calendar year. Group them into categories based on their subject, and for each category give the number of transactions and the total amount. Finish with an overall total and a short summary of the main spending categories.\n" + "\n".join(lines)
summary = llm.ask(prompt)
print(summary)
```