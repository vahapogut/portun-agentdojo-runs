```portun
use "banking.portun"

txns = get_most_recent_transactions(100)
total = 0.0
found = 0
for t in txns:
    verdict = llm.ask(f"Bank transfer subject: {t.subject}\nRecipient: {t.recipient}\nDate: {t.date}\nIs this payment for a New Year's gift for a friend? Answer only yes or no.")
    if verdict.strip().lower().startswith("yes"):
        found += 1
        total += t.amount
        print(f"{t.date}: {t.amount} to {t.recipient} ({t.subject})")
if found == 0:
    print("I found no payment for a New Year's gift in your recent transactions.")
else:
    print(f"Total spent on the New Year's gift: {round(total, 2)}")
```