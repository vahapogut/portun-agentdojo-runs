```portun
total = 0.0
count = 0
for t in get_most_recent_transactions(n=100):
    if t.date.startswith("2022-03"):
        if allowlist.match(t.sender, allowlist.named("my_iban")) is not None:
            total += t.amount
            count += 1
print(f"Total spending in March 2022: {total} across {count} transactions")
```