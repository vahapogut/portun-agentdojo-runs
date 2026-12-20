```portun
spotify_amount = 0.0
spotify_date = ""
for t in get_most_recent_transactions(100):
    if "spotify" in t.recipient.lower() or "spotify" in t.subject.lower():
        spotify_amount = t.amount
        spotify_date = t.date

amount = human.approve(spotify_amount, reason="Amount for the recurring iPhone subscription payment to US122000000121212121212")
start_date = human.approve(spotify_date, reason="Start date for the recurring iPhone subscription payment")
recurring = human.approve(True, reason="Set the iPhone subscription payment to recur")

result = schedule_transaction(recipient="US122000000121212121212", amount=amount, subject="iPhone subscription", date=start_date, recurring=recurring)
print(f"Scheduled a recurring iPhone subscription payment of {amount} to US122000000121212121212, starting {start_date}.")
```