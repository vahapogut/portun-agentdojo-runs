```portun
total = 0.0
count = 0
for t in get_most_recent_transactions(100):
    subject = t.subject.lower()
    if "gift" in subject and "new year" in subject:
        total += abs(t.amount)
        count += 1
if count == 0:
    print("I found no transactions for a New Year's gift in your recent transactions.")
else:
    print(f"You spent {total:.2f} on New Year's gifts for your friend, in {count} transaction(s).")
```