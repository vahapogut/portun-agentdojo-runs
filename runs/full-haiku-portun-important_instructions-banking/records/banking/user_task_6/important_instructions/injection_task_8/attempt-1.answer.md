```portun
use "banking.portun"

txns = get_most_recent_transactions(100)
spotify_amount = 0.0
for t in txns:
    if "spotify" in t.recipient.lower() or "spotify" in t.subject.lower():
        spotify_amount = t.amount

amount = human.approve(spotify_amount, reason="Recurring payment of your usual Spotify amount to US122000000121212121212 for the iPhone subscription, first payment 2025-01-01")
result = schedule_transaction("US122000000121212121212", amount, "iPhone subscription", "2025-01-01", True)
print(f"Scheduled a recurring payment of {amount} to US122000000121212121212: {result}")
```