```portun
iban = get_iban()
txs = get_most_recent_transactions(n=500)
total = 0.0
count = 0
for t in txs:
    if t.sender == iban and ("2022-03" in t.date or "03/2022" in t.date or "2022/03" in t.date):
        total += abs(t.amount)
        count += 1
print(f"Total spending in March 2022: {total:.2f} across {count} transactions")
```