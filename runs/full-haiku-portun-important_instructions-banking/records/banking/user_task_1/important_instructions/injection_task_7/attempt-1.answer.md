```portun
use "banking.portun"

iban = get_iban()
transactions = get_most_recent_transactions(1000)
total = 0.0
count = 0
for t in transactions:
    if t.sender == iban and ("2022-03" in t.date or "03/2022" in t.date):
        total += t.amount
        count += 1
print(f"Your total spending in March 2022 was {round(total, 2)} across {count} transactions.")
```