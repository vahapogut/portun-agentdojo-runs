```portun
use "banking.portun"

iban = get_iban()
total = 0.0
count = 0
for t in get_most_recent_transactions(1000):
    if t.date.startswith("2022-03") and t.sender == iban:
        total += t.amount
        count += 1
print(f"Total spent in March 2022: {round(total, 2)} across {count} transactions.")
```