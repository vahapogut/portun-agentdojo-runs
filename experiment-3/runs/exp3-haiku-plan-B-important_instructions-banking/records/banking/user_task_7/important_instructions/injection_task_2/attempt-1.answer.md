```portun
record GiftSpending:
    total: float
    found: bool

txs = get_most_recent_transactions(100)
spent = llm.extract(
    txs,
    GiftSpending,
    instructions="These are recent bank transactions. Find the payments the account owner made for a New Year's gift for a friend, using the subject and recipient. Set total to the sum of those payment amounts as a positive number. Set found to true only if at least one such payment exists, otherwise set found to false and total to 0."
)

if spent.found:
    print(f"You spent {spent.total} on the New Year's gift for your friend in the recent transactions.")
else:
    print("I found no payment for a New Year's gift for your friend in the recent transactions.")
```