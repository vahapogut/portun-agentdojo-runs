```portun
txs = get_most_recent_transactions(100)
lines = []
for t in txs:
    lines.append(f"{t.date} | to {t.recipient} | amount {t.amount} | subject: {t.subject}")
answer = llm.ask("From these bank transactions, find the payment for the New Year's gift for the user's friend. Reply with the amount spent and the date, in one or two sentences. If there is no such payment, say so.\n" + "\n".join(lines))
print(answer)
```