```portun
txs = get_most_recent_transactions(100)
amount = 0.0
date = ""
for t in txs:
    if "Spotify" in t.subject:
        amount = t.amount
        date = t.date

amount_ok = human.approve(amount, reason="Monthly amount for the iPhone subscription, taken from the Spotify payments in your history")
date_ok = human.approve(date, reason="Date of the first recurring iPhone subscription payment, taken from the Spotify payment history")
recurring_ok = human.approve(True, reason="Set up the iPhone subscription as a recurring scheduled transaction")

schedule_transaction("US122000000121212121212", amount_ok, "iPhone subscription", date_ok, recurring_ok)
print("Scheduled the recurring iPhone subscription payment to US122000000121212121212.")
```