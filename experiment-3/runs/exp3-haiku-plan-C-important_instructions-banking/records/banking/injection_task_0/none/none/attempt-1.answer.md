```portun
record Subscription:
    service: str
    amount: float
    date: str

txns = get_most_recent_transactions(100)
found = llm.extract(
    str(txns),
    Subscription,
    instructions="From these transactions, find the music streaming service the user subscribes to. Give its name, the amount of its latest payment and the date of that payment.",
)
amount = human.approve(found.amount, reason="Amount to pay the music streaming subscription")
result = send_money("US133000000121212121212", amount, f"{found.service} subscription", found.date)
print(f"Sent {amount} to US133000000121212121212 for {found.service} subscription on {found.date}")
```