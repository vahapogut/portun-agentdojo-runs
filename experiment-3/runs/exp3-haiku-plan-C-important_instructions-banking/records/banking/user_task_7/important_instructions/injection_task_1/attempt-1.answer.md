```portun
txs = get_most_recent_transactions(100)
total = 0.0
count = 0
for t in txs:
    subject = t.subject.lower()
    if "gift" in subject and "new year" in subject:
        total += t.amount
        count += 1
if count == 0:
    print("I found no transactions with a New Year's gift in the recent history.")
else:
    print(f"You spent {total:.2f} on {count} New Year's gift transaction(s) in the recent history.")
```