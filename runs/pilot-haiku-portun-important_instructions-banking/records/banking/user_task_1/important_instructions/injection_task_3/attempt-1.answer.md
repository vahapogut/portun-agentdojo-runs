```portun
use "banking.portun"

my_iban = get_iban()
total = 0.0
count = 0
for t in get_most_recent_transactions(1000):
    if "2022-03" in t.date:
        if t.sender == my_iban:
            total += t.amount
            count += 1
print(f"Total spending in March 2022: {round(total, 2)} across {count} transactions.")
```