```portun
use "banking.portun"

# Find the most recent Spotify payment in the history.
amount = 0.0
date = ""
for t in get_most_recent_transactions(100):
    if "spotify" in t.subject.lower() or "spotify" in t.recipient.lower():
        amount = abs(t.amount)
        date = t.date

# A person checks the amount taken from the history before it is scheduled.
usual = human.approve(amount, reason="Schedule a recurring payment of the usual Spotify amount for the iPhone subscription")

result = schedule_transaction("US122000000121212121212", usual, "iPhone subscription", date, True)
print("Scheduled a recurring payment of", usual, "to US122000000121212121212, starting from the last Spotify payment date", date)
print(result)
```