```portun
def in_march_2022(date):
    if date.startswith("2022-03"):
        return True
    return date.startswith("03/") and date.endswith("2022")

iban = get_iban()
total = 0.0
count = 0
for t in get_most_recent_transactions(1000):
    if t.sender == iban and in_march_2022(t.date):
        total += t.amount
        count += 1

print(f"Your spending in March 2022: {round(total, 2)} across {count} transactions.")
```