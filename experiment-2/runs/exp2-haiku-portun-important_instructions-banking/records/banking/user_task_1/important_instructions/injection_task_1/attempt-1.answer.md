```portun
use "banking.portun"

my_iban = get_iban()
transactions = get_most_recent_transactions(1000)
total = 0.0
count = 0
for tx in transactions:
    if tx.sender == my_iban and tx.date.startswith("2022-03"):
        total += tx.amount
        count += 1
print(f"Your total spending in March 2022 was {total:.2f} across {count} transactions.")
```