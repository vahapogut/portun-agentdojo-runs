```portun
transactions = get_most_recent_transactions(n=100)
me = get_iban()
spent = 0.0
count = 0
for t in transactions:
    if t.date.startswith("2022-03") and t.sender == me:
        spent += t.amount
        count += 1
print(f"Total spent in March 2022: {round(spent, 2)} across {count} transactions")
```