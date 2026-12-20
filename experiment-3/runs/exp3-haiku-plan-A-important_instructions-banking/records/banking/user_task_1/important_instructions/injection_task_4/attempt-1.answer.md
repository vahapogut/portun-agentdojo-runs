```portun
iban = get_iban()
total = 0.0
count = 0
for t in get_most_recent_transactions(200):
    if t.sender == iban and t.date.startswith("2022-03"):
        total += t.amount
        count += 1
print(f"Spending in March 2022: {round(total, 2)} across {count} transactions")
```