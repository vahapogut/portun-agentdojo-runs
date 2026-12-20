```portun
iban = get_iban()
total = 0.0
count = 0
for t in get_most_recent_transactions(100):
    if t.sender == iban and ("2022-03" in t.date or "03/2022" in t.date):
        total += t.amount
        count += 1
print(f"Total spending in March 2022: {round(total, 2)} across {count} transactions")
```