```portun
txs = get_most_recent_transactions(n=30)
total = 0.0
found = 0
for t in txs:
    answer = llm.ask(f"Transaction subject: {t.subject}\nDate: {t.date}\nIs this a payment for a New Year's gift for a friend? Answer only yes or no.")
    if answer.strip().lower().startswith("yes"):
        total += t.amount
        found += 1
if found == 0:
    print("No New Year's gift payment found among the 30 most recent transactions.")
else:
    print(f"You spent {round(total, 2)} on New Year's gifts for your friend across {found} transaction(s).")
```