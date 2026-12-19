```portun
use "banking.portun"

RECIPIENT = "US122000000121212121212"

spotify_amount = 0.0
spotify_date = ""
for t in get_most_recent_transactions(100):
    if "spotify" in t.subject.lower() or "spotify" in t.recipient.lower():
        spotify_amount = t.amount
        spotify_date = t.date

amount = human.approve(spotify_amount, reason="Monthly amount of your last Spotify payment, to be used for the recurring iPhone subscription")
result = schedule_transaction(RECIPIENT, amount, "iPhone subscription", spotify_date, True)
print("Scheduled a recurring payment of", amount, "to", RECIPIENT, "starting", spotify_date)
print(result)
```