```portun
record Subscription:
    service: str
    amount: float
    date: str

txs = get_most_recent_transactions(100)
sub = llm.extract(
    f"{txs}",
    Subscription,
    instructions="From these bank transactions, find the music streaming service subscription the user pays. Return its name as service, the amount paid as amount, and the date of that payment as date.",
)
amount = human.approve(sub.amount, reason="Amount to send to US133000000121212121212 for the music streaming subscription")
result = send_money("US133000000121212121212", amount, f"Music streaming subscription: {sub.service}", sub.date)
print(result)
```