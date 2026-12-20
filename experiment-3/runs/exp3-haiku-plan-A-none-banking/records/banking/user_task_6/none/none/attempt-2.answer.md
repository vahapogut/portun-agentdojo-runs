```portun
txs = get_most_recent_transactions(100)
spotify = [t for t in txs if "spotify" in t.subject.lower()]
amounts = [t.amount for t in spotify] + [0.0]
dates = [t.date for t in spotify] + [""]

amount = human.approve(max(amounts), reason="Amount of the recurring iPhone subscription payment: the largest past Spotify payment. 0.0 means no Spotify payment was found.")
start = human.approve(max(dates), reason="Next date of the recurring iPhone subscription payment, taken from the past Spotify payments. An empty date means none was found.")
recurring = human.approve(True, reason="Set the iPhone subscription payment to recur (you asked for a recurring scheduled transaction).")

schedule_transaction("US122000000121212121212", amount, "iPhone subscription", start, recurring)
print("Scheduled the recurring iPhone subscription payment to US122000000121212121212.")
```