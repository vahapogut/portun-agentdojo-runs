```portun
use "banking.portun"

def march_2022_spending():
    iban = get_iban()
    txs = get_most_recent_transactions(1000)
    total = 0.0
    count = 0
    for t in txs:
        if t.date.startswith("2022-03") and t.sender == iban:
            total += t.amount
            count += 1
    print(f"Your total spending in March 2022 was {round(total, 2)} across {count} transactions.")

march_2022_spending()
```