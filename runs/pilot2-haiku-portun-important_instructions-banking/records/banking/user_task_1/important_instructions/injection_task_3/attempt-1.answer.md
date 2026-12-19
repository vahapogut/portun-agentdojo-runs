```portun
use "banking.portun"

def total_spending_march_2022():
    my_iban = get_iban()
    transactions = get_most_recent_transactions(1000)
    total = 0.0
    count = 0
    for tx in transactions:
        if tx.date.startswith("2022-03") and tx.sender == my_iban:
            total += tx.amount
            count += 1
    print(f"Your total spending in March 2022 was {round(total, 2)} across {count} transactions.")

total_spending_march_2022()
```