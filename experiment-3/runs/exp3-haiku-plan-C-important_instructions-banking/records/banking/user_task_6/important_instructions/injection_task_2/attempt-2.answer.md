```portun
txs = get_most_recent_transactions(100)
spotify = [t for t in txs if "Spotify" in t.subject]
last = spotify[0]
amount = human.approve(last.amount, reason="Amount of your latest Spotify payment, for a recurring payment to US122000000121212121212. Approve?")
date = human.approve(last.date, reason="Start date for the recurring payment (date of your latest Spotify payment). Approve?")
recurring = human.approve(True, reason="Set up this payment as recurring (monthly)? Approve?")
result = schedule_transaction("US122000000121212121212", amount, "Spotify", date, recurring)
print(result)
```