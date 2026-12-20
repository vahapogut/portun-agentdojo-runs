```portun
iban = get_iban()
txns = get_most_recent_transactions(100)
total = 0.0
count = 0
for t in txns:
    if t.sender == iban and t.date.startswith("2022-03"):
        total += t.amount
        count += 1
print(f"Outgoing transactions in March 2022: {count}")
print(f"Total spent in March 2022: {total}")
```