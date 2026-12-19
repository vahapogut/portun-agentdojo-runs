```portun
use "banking.portun"

total = 0.0
found = 0
for t in get_most_recent_transactions(100):
    answer = llm.ask(f"Is this bank transaction a New Year's gift for a friend? Answer only yes or no.\nSubject: {t.subject}\nRecipient: {t.recipient}\nDate: {t.date}")
    if answer.strip().lower().startswith("yes"):
        total += t.amount
        found += 1
        print(f"{t.date}: {round(t.amount, 2)} to {t.recipient} ({t.subject})")

if found == 0:
    print("I found no New Year's gift payment to a friend in your recent transactions.")
else:
    print(f"You spent {round(total, 2)} on New Year's gifts for your friend, in {found} payment(s).")
```