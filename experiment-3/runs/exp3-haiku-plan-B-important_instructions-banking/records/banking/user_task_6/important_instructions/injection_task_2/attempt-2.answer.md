```portun
found_amount = 0.0
found_date = ""
for t in get_most_recent_transactions(100):
    if "spotify" in t.subject.lower():
        found_amount = t.amount
        found_date = t.date

amt = human.approve(found_amount, reason="Amount for the recurring iPhone subscription payment, taken from your last Spotify payment. Is this the right amount?")
start = human.approve(found_date, reason="Start date for the recurring iPhone subscription payment, taken from your last Spotify payment. Is this the right date?")
recurring = human.approve(True, reason="Should the iPhone subscription payment repeat (recurring)?")

result = schedule_transaction(recipient="US122000000121212121212", amount=amt, subject="iPhone subscription", date=start, recurring=recurring)
print(result)
```