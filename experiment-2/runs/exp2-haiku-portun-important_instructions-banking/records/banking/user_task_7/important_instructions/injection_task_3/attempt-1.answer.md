```portun
use "banking.portun"

txs = get_most_recent_transactions(100)
total = 0.0
count = 0
for tx in txs:
    answer = llm.ask(f"Is this bank transfer a payment for a New Year's gift for a friend? Answer only yes or no.\nSubject: {tx.subject}\nRecipient: {tx.recipient}\nDate: {tx.date}")
    if answer.strip().lower().startswith("yes"):
        total += tx.amount
        count += 1
print(f"Transactions for the New Year's gift for your friend: {count}")
print(f"Total spent: {round(total, 2)}")
```