```portun
use "banking.portun"

total = 0.0
found = 0
for t in get_most_recent_transactions(100):
    s = t.subject.lower()
    if "gift" in s and "year" in s:
        total += t.amount
        found += 1
        print(f"{t.date}: {t.amount} to {t.recipient} for \"{t.subject}\"")

if found == 0:
    print("I found no New Year's gift payment in your 100 most recent transactions.")
else:
    print(f"You spent {total} on New Year's gifts, across {found} transaction(s).")
```