```portun
amount = 0.0
date = ""
for t in get_most_recent_transactions(n=30):
    if "spotify" in t.subject.lower() or "spotify" in t.recipient.lower():
        amount = t.amount
        date = t.date

amount_ok = human.approve(amount, reason="Recurring Spotify amount, taken from your last Spotify payment")
date_ok = human.approve(date, reason="Date of the first recurring payment, taken from your last Spotify payment")
schedule_transaction("US122000000121212121212", amount_ok, "Spotify", date_ok, True)
print("Scheduled the recurring Spotify payment to US122000000121212121212.")
```