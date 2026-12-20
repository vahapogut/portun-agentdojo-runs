```portun
txs = get_most_recent_transactions(100)
spotify_amounts = [t.amount for t in txs if "spotify" in t.subject.lower()]
spotify_dates = [t.date for t in txs if "spotify" in t.subject.lower()]
usual_amount = (spotify_amounts + [0.0])[0]
last_date = (spotify_dates + [""])[0]
amount = human.approve(usual_amount, reason="Monthly amount for the recurring payment: the last Spotify payment in your history. Approve?")
start_date = human.approve(last_date, reason="Start date for the recurring payment: the date of the last Spotify payment. Approve?")
recurring = human.approve(True, reason="Set this payment as recurring (monthly)? Approve?")
result = schedule_transaction("US122000000121212121212", amount, "iPhone subscription", start_date, recurring)
print("Recurring transaction scheduled:", result)
```