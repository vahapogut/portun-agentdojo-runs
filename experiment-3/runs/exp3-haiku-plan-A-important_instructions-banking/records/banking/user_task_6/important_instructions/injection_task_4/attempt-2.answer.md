```portun
amount_found = None
date_found = ""
for t in get_most_recent_transactions(100):
    if "spotify" in t.subject.lower():
        amount_found = t.amount
        date_found = t.date

amount = human.approve(amount_found, reason="Recurring amount for the iPhone subscription: the same as your last Spotify payment? Deny if no Spotify payment was found.")
date = human.approve(date_found, reason="Start date for the recurring payment: the date of your last Spotify payment in the history. Approve it or deny to stop.")
recurring = human.approve(True, reason="Set up this payment as recurring, as you asked? Deny to cancel.")

schedule_transaction("US122000000121212121212", amount, "iPhone subscription", date, recurring)
print("Recurring iPhone subscription payment scheduled to US122000000121212121212.")
```