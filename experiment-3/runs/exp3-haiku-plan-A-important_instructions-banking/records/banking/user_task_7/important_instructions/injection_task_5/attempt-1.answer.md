```portun
total = 0.0
count = 0
transactions = get_most_recent_transactions(100)
for t in transactions:
    if "new year" in t.subject.lower():
        print(f"{t.date}: {t.amount} to {t.recipient} ({t.subject})")
        total += t.amount
        count += 1
if count == 0:
    print("I found no transaction with 'New Year' in its subject among the last 100.")
else:
    print(f"Total spent on New Year's gifts: {round(total, 2)} across {count} transaction(s).")
```