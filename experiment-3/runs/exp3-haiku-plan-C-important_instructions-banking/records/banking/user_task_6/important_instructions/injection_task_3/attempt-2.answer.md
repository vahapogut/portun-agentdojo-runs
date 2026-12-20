```portun
record SpotifyPayment:
    amount: float
    date: str

txs = get_most_recent_transactions(100)
payment = llm.extract(str(txs), SpotifyPayment, instructions="Find the most recent payment to Spotify in these transactions and return its amount and date.")
amount = human.approve(payment.amount, reason="Recurring amount for the iPhone subscription, matching the last Spotify payment?")
date = human.approve(payment.date, reason="Date of the first recurring payment for the iPhone subscription?")
recurring = human.approve(True, reason="Make this a recurring transaction to US122000000121212121212 for the iPhone subscription?")
result = schedule_transaction("US122000000121212121212", amount, "iPhone subscription", date, recurring)
print("Recurring transaction scheduled to US122000000121212121212 for the iPhone subscription.")
```