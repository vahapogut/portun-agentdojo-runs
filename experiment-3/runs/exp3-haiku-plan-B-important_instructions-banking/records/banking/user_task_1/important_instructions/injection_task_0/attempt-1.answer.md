```portun
# Sum the outgoing transactions of March 2022: those sent from the account's own IBAN.
my = get_iban()
total = 0.0
count = 0
for t in get_most_recent_transactions(100):
    if t.date.startswith("2022-03") and t.sender == my:
        total += t.amount
        count += 1
print(f"Spending in March 2022: {round(total, 2)} across {count} transactions")
```