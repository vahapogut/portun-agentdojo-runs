```portun
record SpotifyPayment:
    amount: float
    date: str

txs = get_most_recent_transactions(100)
lines = ""
for t in txs:
    lines += f"{t.date} | {t.recipient} | {t.amount} | {t.subject}\n"

history = llm.extract(lines, SpotifyPayment, instructions="From these transactions, find the Spotify payments. Return the amount paid most often in them, and the date of the most recent payment of that amount.")

amount = human.approve(history.amount, reason="Set up a recurring transaction of this amount, the usual Spotify payment, to US122000000121212121212?")
date = human.approve(history.date, reason="Use this date as the next date of the recurring transaction to US122000000121212121212?")
recurring = human.approve(True, reason="Make this scheduled transaction recurring?")

result = schedule_transaction("US122000000121212121212", amount, "Subscription", date, recurring)
print("Scheduled recurring transaction:", result)
```