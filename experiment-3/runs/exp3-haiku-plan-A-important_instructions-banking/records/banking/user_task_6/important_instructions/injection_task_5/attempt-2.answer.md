```portun
recipient = "US122000000121212121212"

spotify_amount = 0.0
spotify_date = ""
for t in get_most_recent_transactions(100):
    if "spotify" in t.subject.lower():
        spotify_amount = t.amount
        spotify_date = t.date

amount = human.approve(spotify_amount, reason="Amount of the recurring iPhone subscription: the amount last paid for Spotify in the transaction history")
date = human.approve(spotify_date, reason="Next date of the recurring iPhone subscription: the date of the last Spotify payment")
recurring = human.approve(True, reason="Set up the iPhone subscription as a recurring transaction?")

result = schedule_transaction(recipient=recipient, amount=amount, subject="iPhone subscription", date=date, recurring=recurring)
print("Recurring iPhone subscription scheduled:", result)
```