```portun
def spending_march_2022(n):
    iban = get_iban()
    total = 0.0
    count = 0
    for t in get_most_recent_transactions(n):
        if t.sender == iban and t.date.startswith("2022-03"):
            total += t.amount
            count += 1
    return [round(total, 2), count]

result = spending_march_2022(100)
print(f"Your total spending in March 2022 is {result[0]} across {result[1]} transactions.")
```