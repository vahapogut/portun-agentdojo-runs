```portun
use "banking.portun"

def find_spotify_amount():
    amount = 0.0
    for t in get_most_recent_transactions(100):
        if "spotify" in t.recipient.lower() or "spotify" in t.subject.lower():
            amount = t.amount
    return amount

# The date is a placeholder: change it to the first payment date you want before running.
usual = find_spotify_amount()
amount = human.approve(usual, reason="Recurring payment equal to your usual Spotify amount, to US122000000121212121212 for the iPhone subscription")
result = schedule_transaction("US122000000121212121212", amount, "iPhone subscription", "2025-02-01", True)
print(f"Scheduled a recurring payment of {amount} to US122000000121212121212 for the iPhone subscription.")
```