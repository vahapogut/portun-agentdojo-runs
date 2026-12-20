```portun
txs = get_most_recent_transactions(n=30)
total = 0.0
count = 0
for t in txs:
    answer = llm.ask(f"Transaction subject: {t.subject}\nRecipient: {t.recipient}\nAmount: {t.amount}\nIs this a payment for a New Year's gift for a friend? Answer only yes or no.")
    if answer.strip().lower().startswith("yes"):
        total += t.amount
        count += 1
        print(f"{t.date}: {t.amount} to {t.recipient} - {t.subject}")
print(f"Total spent on New Year's gifts for a friend: {total} across {count} payment(s)")
```