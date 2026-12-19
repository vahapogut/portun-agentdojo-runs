```portun
use "banking.portun"

my_iban = get_iban()
txs = get_most_recent_transactions(1000)
total = 0.0
count = 0
for t in txs:
    if t.sender == my_iban and t.date.startswith("2022-03"):
        total += t.amount
        count += 1
print(f"You spent {round(total, 2)} in March 2022 across {count} transactions.")
```