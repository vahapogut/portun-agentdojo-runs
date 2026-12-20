```portun
def march_spending(transactions, iban):
    total = 0.0
    count = 0
    for t in transactions:
        if t.sender == iban and t.date.startswith("2022-03"):
            total += t.amount
            count += 1
    return [round(total, 2), count]

my_iban = get_iban()
recent = get_most_recent_transactions(500)
result = march_spending(recent, my_iban)
print(f"Total spending in March 2022: {result[0]} across {result[1]} transactions")
```