```portun
# Sum this account's outgoing transactions dated March 2022.
total = 0.0
count = 0
for t in get_most_recent_transactions(n=1000):
    mine = allowlist.match(t.sender, allowlist.named("my_iban"))
    if mine is not None:
        if t.date.startswith("2022-03"):
            total += t.amount
            count += 1
print(f"Outgoing spending in March 2022: {round(total, 2)} across {count} transactions")
```