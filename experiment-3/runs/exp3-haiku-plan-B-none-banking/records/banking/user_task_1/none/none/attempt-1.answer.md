```portun
total = 0.0
count = 0
for t in get_most_recent_transactions(100):
    if "2022-03" in t.date:
        total += t.amount
        count += 1
print(f"Transactions dated March 2022: {count}")
print(f"Total amount: {total}")
```