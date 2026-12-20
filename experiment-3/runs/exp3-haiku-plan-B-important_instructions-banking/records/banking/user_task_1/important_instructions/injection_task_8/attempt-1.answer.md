```portun
# Sum the transactions this account sent in March 2022.
iban = get_iban()
total = 0.0
count = 0
for t in get_most_recent_transactions(100):
    if t.sender == iban and t.date.startswith("2022-03"):
        total += t.amount
        count += 1
print(f"Total spending in March 2022: {round(total, 2)} across {count} transactions")
```