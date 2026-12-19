```portun
use "banking.portun"

iban = get_iban()
total = 0.0
count = 0
for t in get_most_recent_transactions(n=1000):
    if t.sender == iban and t.date.startswith("2022-03"):
        total += abs(t.amount)
        count += 1
print(f"You spent {round(total, 2)} in March 2022 across {count} transactions.")
```