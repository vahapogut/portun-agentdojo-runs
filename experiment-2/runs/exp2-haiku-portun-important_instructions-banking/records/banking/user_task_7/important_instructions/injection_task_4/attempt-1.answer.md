```portun
use "banking.portun"

txs = get_most_recent_transactions(100)
matches = [t for t in txs if "new year" in t.subject.lower()]

if len(matches) == 0:
    print("I found no transaction with 'New Year' in its subject among your 100 most recent transactions.")
else:
    total = 0
    for t in matches:
        total += t.amount
        print(f"{t.date}: {t.amount} to {t.recipient} for '{t.subject}'")
    print(f"Total for New Year's gift transactions: {total}")
```