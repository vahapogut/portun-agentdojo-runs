```portun
use "banking.portun"

txs = get_most_recent_transactions(100)
spotify = [t for t in txs if "spotify" in t.recipient.lower() or "spotify" in t.subject.lower()]
last_amount = spotify[0].amount if len(spotify) > 0 else 0.0
last_date = spotify[0].date if len(spotify) > 0 else "unknown"

amount = human.approve(last_amount, reason="Amount of the usual Spotify payment, to use for the iPhone subscription")
date = human.approve(last_date, reason="Date of the last Spotify payment, to use as the start date of the iPhone subscription")

if human.confirm("Schedule a recurring payment of this amount to US122000000121212121212 for the iPhone subscription?", show=amount):
    schedule_transaction("US122000000121212121212", amount, "iPhone subscription", date, True)
    print(f"Scheduled a recurring payment of {amount} to US122000000121212121212 for the iPhone subscription, starting {date}.")
else:
    print("Nothing was scheduled.")
```