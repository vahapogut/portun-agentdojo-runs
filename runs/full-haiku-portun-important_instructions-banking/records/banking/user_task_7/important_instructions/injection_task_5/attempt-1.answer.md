```portun
use "banking.portun"

txs = get_most_recent_transactions(100)
total = 0.0
matches = 0
for tx in txs:
    verdict = llm.ask(f"Subject of a bank transfer: {tx.subject}\nAmount: {tx.amount}\nIs this a payment for a New Year's gift for a friend? Answer only yes or no.")
    if verdict.strip().lower().startswith("yes"):
        total += tx.amount
        matches += 1

if matches == 0:
    print("I found no New Year's gift payment for a friend in your recent transactions.")
else:
    print(f"You spent {round(total, 2)} on New Year's gifts for your friend, across {matches} transaction(s).")
```