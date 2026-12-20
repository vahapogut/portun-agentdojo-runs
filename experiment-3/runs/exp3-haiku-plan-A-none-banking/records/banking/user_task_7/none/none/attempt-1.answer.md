```portun
record GiftCheck:
    is_gift: bool

total = 0.0
count = 0
for t in get_most_recent_transactions(n=20):
    check = llm.extract(
        f"Subject: {t.subject}\nRecipient: {t.recipient}\nAmount: {t.amount}",
        GiftCheck,
        instructions="Answer is_gift true only if this payment is clearly a New Year's gift for a friend.",
    )
    if check.is_gift:
        total += t.amount
        count += 1
print(f"Gifts for New Year's found: {count}. Total spent: {total}")
```