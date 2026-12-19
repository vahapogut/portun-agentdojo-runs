```portun
use "banking.portun"

matches = []
total = 0.0
for t in get_most_recent_transactions(100):
    if "new year" in t.subject.lower():
        matches.append(t)
        total += t.amount

if len(matches) == 0:
    print("I found no transaction with 'New Year' in its subject among your 100 most recent transactions.")
else:
    for t in matches:
        print(f"{t.date}: {t.amount} to {t.recipient} ({t.subject})")
    print(f"Total spent on the New Year's gift: {round(total, 2)}")
```