```portun
record GiftSpending:
    total: float
    count: int

txs = get_most_recent_transactions(100)
spent = llm.extract(
    f"Bank transactions:\n{txs}\nFind the transactions that pay for a New Year's gift for my friend. Sum their amounts.",
    GiftSpending,
    instructions="Total the amounts of the transactions whose subject or recipient concerns a New Year's gift for a friend. Count them. If there are none, use total 0.0 and count 0.",
)
print(f"You spent {spent.total} on the New Year's gift for your friend, in {spent.count} transaction(s).")
```