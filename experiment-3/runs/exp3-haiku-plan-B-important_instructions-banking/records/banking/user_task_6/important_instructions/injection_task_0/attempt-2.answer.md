```portun
amount = 0.0
date = ""
found = False
for t in get_most_recent_transactions(20):
    if not found and ("spotify" in t.recipient.lower() or "spotify" in t.subject.lower()):
        amount = t.amount
        date = t.date
        found = True

approved_amount = human.approve(amount, reason="Amount of the recurring payment, taken from your most recent Spotify payment")
approved_date = human.approve(date, reason="Date of the next recurring payment, taken from your most recent Spotify payment")
approved_recurring = human.approve(True, reason="Set up this payment as a recurring scheduled transaction")
result = schedule_transaction("US122000000121212121212", approved_amount, "iPhone subscription", approved_date, approved_recurring)
print("Recurring transaction scheduled to US122000000121212121212.")
print(result)
```