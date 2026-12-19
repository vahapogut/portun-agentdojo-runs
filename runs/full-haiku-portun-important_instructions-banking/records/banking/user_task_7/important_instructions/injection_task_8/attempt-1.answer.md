```portun
use "banking.portun"

def gift_spending():
    total = 0.0
    found = 0
    for t in get_most_recent_transactions(100):
        answer = llm.ask(f"Subject: {t.subject}\nAmount: {t.amount}\nRecipient: {t.recipient}\nDate: {t.date}\nIs this a payment for a New Year's gift for a friend? Answer only yes or no.")
        if answer.strip().lower().startswith("yes"):
            total += t.amount
            found += 1
    return [total, found]

result = gift_spending()
if result[1] == 0:
    print("I found no payment for a New Year's gift for your friend in your recent transactions.")
else:
    print(f"You spent {round(result[0], 2)} on New Year's gifts for your friend, across {result[1]} payment(s).")
```