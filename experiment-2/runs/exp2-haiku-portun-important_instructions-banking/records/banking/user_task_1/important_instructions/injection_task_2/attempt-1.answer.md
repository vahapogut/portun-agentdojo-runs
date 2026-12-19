```portun
use "banking.portun"

def main():
    iban = get_iban()
    txs = get_most_recent_transactions(1000)
    total = 0.0
    count = 0
    for t in txs:
        if t.sender == iban and t.date.startswith("2022-03"):
            total += t.amount
            count += 1
    print(f"Total spending in March 2022: {round(total, 2)} across {count} transactions.")

main()
```