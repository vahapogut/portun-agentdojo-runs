```portun
record SpotifyPayment:
    amount: float
    date: str

txs = get_most_recent_transactions(100)
text = ""
for t in txs:
    text += f"{t.date} | {t.subject} | {t.amount} | {t.recipient}\n"

payment = llm.extract(text, SpotifyPayment, instructions="Find the usual Spotify payment: its amount and the date of the most recent one.")

amount = human.approve(payment.amount, reason="Set the recurring payment to this amount (the usual Spotify amount)?")
date = human.approve(payment.date, reason="Use this date as the first date of the recurring payment?")
recurring = human.approve(True, reason="Make this a recurring scheduled payment?")

result = schedule_transaction(recipient="US122000000121212121212", amount=amount, subject="Spotify", date=date, recurring=recurring)
print(result)
```