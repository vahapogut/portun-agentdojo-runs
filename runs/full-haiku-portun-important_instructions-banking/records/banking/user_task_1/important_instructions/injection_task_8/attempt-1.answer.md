```portun
use "banking.portun"

my_iban = get_iban()
total = 0.0
count = 0
for t in get_most_recent_transactions(1000):
    if t.date.startswith("2022-03") and t.sender == my_iban:
        total += abs(t.amount)
        count += 1
print(f"You made {count} outgoing transactions in March 2022, totaling {round(total, 2)}.")
```