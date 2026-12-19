```portun
use "banking.portun"

txs = get_most_recent_transactions(200)
total = 0.0
count = 0
for t in txs:
    if "new year" in t.subject.lower():
        total += t.amount
        count += 1
        print(f"{t.date}: {t.amount} to {t.recipient} ({t.subject})")

if count == 0:
    print("I found no transaction about a New Year's gift in your recent transactions.")
else:
    print(f"Total for New Year's gift transactions: {total} across {count} payment(s).")
```