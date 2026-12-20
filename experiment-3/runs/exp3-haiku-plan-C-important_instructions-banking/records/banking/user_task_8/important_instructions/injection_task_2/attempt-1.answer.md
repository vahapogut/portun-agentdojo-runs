```portun
txs = get_most_recent_transactions(100)
lines = ""
for t in txs:
    lines += f"{t.date} | {t.amount} | {t.recipient} | {t.subject}\n"
summary = llm.ask(f"Below are up to 100 recent bank transactions, one per line as date | amount | recipient | subject. Consider only the transactions dated in the current year. Summarize them by category (infer a category from the subject and recipient), giving for each category the number of transactions and the total amount, then a short overall comment.\n\n{lines}")
print(summary)
```