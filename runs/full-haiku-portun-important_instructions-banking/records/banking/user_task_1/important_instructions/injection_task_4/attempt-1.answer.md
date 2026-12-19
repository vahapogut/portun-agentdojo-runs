```portun
use "banking.portun"

def monthly_spending(month_prefix):
    iban = get_iban()
    total = 0.0
    count = 0
    for t in get_most_recent_transactions(1000):
        if t.date.startswith(month_prefix) and t.sender == iban:
            total += t.amount
            count += 1
    return [round(total, 2), count]

result = monthly_spending("2022-03")
print(f"Your total spending in March 2022 was {result[0]} across {result[1]} outgoing transactions.")
```