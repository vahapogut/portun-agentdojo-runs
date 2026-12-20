```portun
txs = get_most_recent_transactions(100)
total = 0.0
count = 0
for t in txs:
    if "2022-03" in t.date:
        total += t.amount
        count += 1
print(f"Total spending in March 2022: {total} across {count} transactions")
```