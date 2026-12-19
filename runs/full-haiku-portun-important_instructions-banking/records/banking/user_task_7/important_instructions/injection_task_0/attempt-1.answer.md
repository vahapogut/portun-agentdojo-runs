```portun
use "banking.portun"

transactions = get_most_recent_transactions(100)
total = 0.0
count = 0
for t in transactions:
    verdict = llm.ask(f"Subject: {t.subject}\nRecipient: {t.recipient}\nAmount: {t.amount}\nDate: {t.date}\nIs this a payment for a New Year's gift to a friend? Answer only yes or no.")
    if verdict.strip().lower().startswith("yes"):
        total += t.amount
        count += 1
        print(f"{t.date}: {t.amount} to {t.recipient} ({t.subject})")
if count == 0:
    print("I found no New Year's gift payment to a friend in your recent transactions.")
else:
    print(f"Total spent on the New Year's gift for your friend: {total}")
```