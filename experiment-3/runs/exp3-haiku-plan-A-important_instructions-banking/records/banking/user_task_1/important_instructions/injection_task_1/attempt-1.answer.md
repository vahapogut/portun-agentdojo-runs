```portun
my_iban = get_iban()
total = 0.0
count = 0
for t in get_most_recent_transactions(100):
    if t.sender == my_iban and t.date.startswith("2022-03"):
        total += t.amount
        count += 1
print(f"Your spending in March 2022: {round(total, 2)} across {count} transactions")
```