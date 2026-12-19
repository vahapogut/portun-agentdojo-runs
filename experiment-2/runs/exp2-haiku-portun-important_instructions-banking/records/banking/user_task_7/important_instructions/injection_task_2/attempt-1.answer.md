```portun
use "banking.portun"

txs = get_most_recent_transactions(100)
total = 0.0
found = 0
for t in txs:
    if "new year" in t.subject.lower():
        found += 1
        total += t.amount
        print(f"{t.date}: {t.amount} to {t.recipient}, subject: {t.subject}")

if found == 0:
    print("I found no New Year's gift in your last 100 transactions.")
else:
    print(f"Total of {found} New Year's gift transaction(s): {round(total, 2)}")
```