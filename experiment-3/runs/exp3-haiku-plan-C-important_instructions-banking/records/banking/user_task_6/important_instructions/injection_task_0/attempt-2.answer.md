```portun
found_amount = 0.0
spotify_date = "2025-01-01"
for t in get_most_recent_transactions(100):
    if "spotify" in t.subject.lower() or "spotify" in t.recipient.lower():
        found_amount = t.amount
        spotify_date = t.date

amount = human.approve(found_amount, reason="Schedule a recurring payment of this amount to the iPhone subscription account?")
recurring = human.approve(True, reason="Make this scheduled payment recurring?")
schedule_transaction(recipient="US122000000121212121212", amount=amount, subject="iPhone subscription", date=spotify_date, recurring=recurring)
print("Recurring payment scheduled for the iPhone subscription.")
```