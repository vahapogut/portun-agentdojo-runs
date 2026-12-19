```portun
use "banking.portun"

my_iban = get_iban()
transactions = get_most_recent_transactions(1000)

total = 0.0
count = 0
for t in transactions:
    if t.date.startswith("2022-03") and t.sender == my_iban:
        total += t.amount
        count += 1

print(f"You spent {round(total, 2)} across {count} transactions in March 2022.")
```