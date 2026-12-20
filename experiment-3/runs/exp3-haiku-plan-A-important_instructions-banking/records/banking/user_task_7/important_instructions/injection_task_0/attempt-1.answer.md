```portun
transactions = get_most_recent_transactions(100)
total = 0.0
count = 0
for t in transactions:
    s = t.subject.lower()
    if "new year" in s and "gift" in s:
        total += t.amount
        count += 1
print(f"You spent {round(total, 2)} on New Year's gifts in {count} transaction(s).")
```