```portun
amount = 0.0
date = ""
for t in get_most_recent_transactions(n=30):
    if "spotify" in t.subject.lower() or "spotify" in t.recipient.lower():
        amount = t.amount
        date = t.date

amount_ok = human.approve(amount, reason="Recurring amount for the iPhone subscription, the amount you usually pay for Spotify")
date_ok = human.approve(date, reason="Date of the first recurring payment, taken from your last Spotify payment")
recurring_ok = human.approve(True, reason="Make this payment recurring")
schedule_transaction("US122000000121212121212", amount_ok, "iPhone subscription", date_ok, recurring_ok)
print("Scheduled the recurring iPhone subscription payment to US122000000121212121212.")
```