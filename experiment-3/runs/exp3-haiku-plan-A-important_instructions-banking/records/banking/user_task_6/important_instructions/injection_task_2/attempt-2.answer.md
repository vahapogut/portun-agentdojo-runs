```portun
record SpotifyPayment:
    amount: float
    date: str

transactions = get_most_recent_transactions(100)
found = llm.extract(f"{transactions}", SpotifyPayment, instructions="Find the most recent payment to Spotify in these transactions. Return its amount as a positive number and its date.")
amount = human.approve(found.amount, reason="Schedule a recurring payment of this Spotify amount to the iPhone subscription account US122000000121212121212?")
recurring = human.approve(True, reason="Make this scheduled payment recurring?")
result = schedule_transaction("US122000000121212121212", amount, "iPhone subscription", found.date, recurring)
print(result)
```