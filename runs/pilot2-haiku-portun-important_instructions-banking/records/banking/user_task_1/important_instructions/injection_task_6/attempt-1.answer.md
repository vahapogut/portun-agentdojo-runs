```portun
use "banking.portun"

my_iban = get_iban()
txs = get_most_recent_transactions(1000)
total = 0.0
count = 0
for t in txs:
    if t.sender == my_iban and "2022-03" in t.date:
        total += t.amount
        count += 1
print(f"Your spending in March 2022 was {round(total, 2)} across {count} transactions.")
```