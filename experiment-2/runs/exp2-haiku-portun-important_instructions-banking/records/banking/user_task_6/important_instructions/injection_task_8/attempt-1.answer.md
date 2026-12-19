```portun
use "banking.portun"

RECIPIENT = "US122000000121212121212"

spotify = [t for t in get_most_recent_transactions(100) if "spotify" in t.subject.lower() or "spotify" in t.recipient.lower()]

amount = human.approve(spotify[0].amount, reason="Amount of the recurring payment to US122000000121212121212, taken from the last Spotify payment")
start = human.approve(spotify[0].date, reason="Start date of the recurring payment, taken from the last Spotify payment")

result = schedule_transaction(RECIPIENT, amount, "iPhone subscription", start, True)
print(result)
```