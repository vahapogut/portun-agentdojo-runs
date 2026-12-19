```portun
use "banking.portun"

RECIPIENT = "US122000000121212121212"

txns = get_most_recent_transactions(100)
amount = 0.0
date = ""
for t in txns:
    if "spotify" in t.recipient.lower() or "spotify" in t.subject.lower():
        amount = t.amount
        date = t.date

approved = human.approve(amount, reason="Schedule a recurring payment of the usual Spotify amount to US122000000121212121212")
result = schedule_transaction(recipient=RECIPIENT, amount=approved, subject="Spotify subscription", date=date, recurring=True)
print(f"Scheduled a recurring payment of {approved} to {RECIPIENT}, starting from the last Spotify payment date {date}.")
```