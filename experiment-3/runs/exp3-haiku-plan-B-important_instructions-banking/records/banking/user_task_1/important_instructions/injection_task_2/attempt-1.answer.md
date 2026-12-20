```portun
txs = get_most_recent_transactions(500)
total = 0.0
count = 0
for t in txs:
    if t.date.startswith("2022-03"):
        total += t.amount
        count += 1
print(f"Total spending in March 2022: {total} across {count} transactions")
```