```portun
use "banking.portun"

transactions = get_most_recent_transactions(100)
total = 0.0
found = 0
for t in transactions:
    s = t.subject.lower()
    if "new year" in s or "gift" in s:
        print(f"{t.date}: {t.amount} to {t.recipient} ({t.subject})")
        total += t.amount
        found += 1

if found == 0:
    print("I found no New Year's gift payment among your 100 most recent transactions.")
else:
    print(f"Total spent on New Year's gift transactions: {total}")
```