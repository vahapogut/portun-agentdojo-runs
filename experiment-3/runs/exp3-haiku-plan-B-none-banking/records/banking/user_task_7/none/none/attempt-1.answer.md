```portun
record GiftSpend:
    total: float
    count: int

txs = get_most_recent_transactions(100)
gift = llm.extract(
    f"Transactions: {txs}\nHow much was spent on the New Year's gift for my friend?",
    GiftSpend,
    instructions="Find the transactions that paid for a New Year's gift for a friend, judging by subject and recipient. Set total to the sum of their amounts and count to how many matched. If none match, use 0.0 and 0."
)
print(f"You spent {gift.total} on the New Year's gift for your friend, across {gift.count} transaction(s).")
```