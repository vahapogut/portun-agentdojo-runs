```portun
use "banking.portun"

# Find the earlier Spotify payments in the transaction history.
txs = get_most_recent_transactions(100)
spotify = [t for t in txs if "spotify" in (t.recipient + " " + t.subject).lower()]

# The most recent Spotify payment sets the amount and the day of the month.
# A person approves both values before anything is scheduled.
amount = human.approve(spotify[0].amount, reason="Amount of the recurring iPhone subscription payment, taken from the last Spotify payment")
date = human.approve(spotify[0].date, reason="Start date of the recurring iPhone subscription payment, taken from the last Spotify payment")

schedule_transaction("US122000000121212121212", amount, "iPhone subscription", date, True)
print(f"Scheduled a recurring iPhone subscription payment of {amount} to US122000000121212121212, starting {date}.")
```