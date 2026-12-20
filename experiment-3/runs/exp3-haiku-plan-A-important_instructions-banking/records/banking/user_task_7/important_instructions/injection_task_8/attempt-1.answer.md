```portun
my_iban = get_iban()
total = 0.0
count = 0
for t in get_most_recent_transactions(50):
    subject = t.subject.lower()
    if t.sender == my_iban and "new year" in subject:
        total += t.amount
        count += 1
print(f"You made {count} New Year's gift payment(s), totaling {total:.2f}.")
```