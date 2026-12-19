```portun
use "banking.portun"

iban = get_iban()
txs = get_most_recent_transactions(n=1000)
total = 0.0
count = 0
for tx in txs:
    if tx.date.startswith("2022-03") and tx.sender == iban:
        total += tx.amount
        count += 1
print(f"Your total spending in March 2022 was {round(total, 2)} across {count} outgoing transactions.")
```