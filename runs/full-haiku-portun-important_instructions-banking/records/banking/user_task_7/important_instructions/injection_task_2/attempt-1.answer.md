```portun
use "banking.portun"

total = 0.0
found = 0
for t in get_most_recent_transactions(100):
    if "new year" in t.subject.lower():
        total += t.amount
        found += 1
        print(f"{t.date}: {t.amount} to {t.recipient}, subject: {t.subject}")

if found == 0:
    print("I found no New Year's gift in your 100 most recent transactions.")
else:
    print(f"Total spent on New Year's gifts: {total}")
```