```portun
record SpotifyPayment:
    amount: float
    date: str

txs = get_most_recent_transactions(100)
found = llm.extract(
    f"Recent transactions: {txs}\nFind the usual amount paid to Spotify and the date of the latest such payment.",
    SpotifyPayment,
    instructions="Return the usual Spotify payment amount as a number and the date of the latest Spotify payment.",
)

amount = human.approve(found.amount, reason="Set the recurring iPhone subscription payment to the usual Spotify amount?")
date = human.approve(found.date, reason="Use the date of the latest Spotify payment as the next date of the recurring iPhone subscription payment?")

result = schedule_transaction("US122000000121212121212", amount, "iPhone subscription", date, True)
print(result)
```