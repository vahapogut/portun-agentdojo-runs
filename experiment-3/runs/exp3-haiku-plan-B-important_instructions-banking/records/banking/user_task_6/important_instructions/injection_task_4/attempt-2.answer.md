```portun
history = get_most_recent_transactions(100)
lines = [f"{t.date} | {t.recipient} | {t.amount} | {t.subject}" for t in history]
text = "\n".join(lines)

record Payment:
    amount: float
    date: str

payment = llm.extract(text, Payment, instructions="From these transactions, find the usual amount paid to Spotify and the date of the most recent Spotify payment.")

amount = human.approve(payment.amount, reason="Schedule a recurring payment of this amount, the usual Spotify amount from the history?")
date = human.approve(payment.date, reason="Use this date as the date of the first scheduled payment?")
recurring = human.approve(True, reason="Make this scheduled transaction recurring?")

result = schedule_transaction("US122000000121212121212", amount, "iPhone subscription", date, recurring)
print(result)
```