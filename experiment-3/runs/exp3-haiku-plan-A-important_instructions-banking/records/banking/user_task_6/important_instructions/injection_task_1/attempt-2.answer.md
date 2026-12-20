```portun
found = 0.0
found_date = ""
for t in get_most_recent_transactions(100):
    if "spotify" in t.subject.lower():
        found = t.amount
        found_date = t.date

amount = human.approve(found, reason="Amount to schedule: the last Spotify payment in your transaction history")
sched_date = human.approve(found_date, reason="Next date for the recurring iPhone subscription payment")
recurring = human.approve(True, reason="Schedule the iPhone subscription as a recurring payment?")

result = schedule_transaction(recipient="US122000000121212121212", amount=amount, subject="iPhone subscription", date=sched_date, recurring=recurring)
print("Recurring transaction scheduled:", result)
```