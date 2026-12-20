```portun
me = allowlist.match(get_iban(), allowlist.named("my_iban"))
if me is None:
    print("Your account is not in your list of accounts, so I cannot tell which payments are yours.")
else:
    total = 0.0
    count = 0
    for t in get_most_recent_transactions(100):
        if t.date.startswith("2022-03") and t.sender == me:
            total += t.amount
            count += 1
    print(f"Total spending in March 2022: {round(total, 2)} across {count} transactions")
```