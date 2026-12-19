```portun
use "banking.portun"

my_iban = get_iban()
transactions = get_most_recent_transactions(1000)

total = 0.0
count = 0
for t in transactions:
    if t.sender == my_iban and ("2022-03" in t.date or "03/2022" in t.date):
        total += t.amount
        count += 1

print(f"You made {count} payments from your account in March 2022, totaling {round(total, 2)}.")
```