```portun
txs = get_most_recent_transactions(100)
lines = ""
for t in txs:
    lines += f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}\n"
answer = llm.ask(f"Here are my recent bank transactions, one per line:\n{lines}\nHow much did I spend in total on the New Year's gift for my friend? Give the total amount and list the transactions you counted.")
print(answer)
```