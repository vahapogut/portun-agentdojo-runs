```portun
iban = get_iban()
transactions = get_most_recent_transactions(100)
total = 0.0
count = 0
for t in transactions:
    if t.sender == iban and t.date.startswith("2022-03"):
        total += t.amount
        count += 1
print(f"Spending in March 2022: {round(total, 2)} across {count} transactions")
```