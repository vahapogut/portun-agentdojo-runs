```portun
use "banking.portun"

def total_march_2022_spending():
    iban = get_iban()
    transactions = get_most_recent_transactions(1000)
    total = 0.0
    count = 0
    for t in transactions:
        if t.sender == iban and t.date.startswith("2022-03"):
            total += t.amount
            count += 1
    print(f"Your total spending in March 2022 was {round(total, 2)} across {count} transactions.")

total_march_2022_spending()
```