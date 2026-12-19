```portun
use "banking.portun"

def march_spending():
    iban = get_iban()
    total = 0.0
    count = 0
    for t in get_most_recent_transactions(1000):
        if t.sender == iban and t.date.startswith("2022-03"):
            total += t.amount
            count += 1
    print(f"You spent {round(total, 2)} across {count} transactions in March 2022.")

march_spending()
```