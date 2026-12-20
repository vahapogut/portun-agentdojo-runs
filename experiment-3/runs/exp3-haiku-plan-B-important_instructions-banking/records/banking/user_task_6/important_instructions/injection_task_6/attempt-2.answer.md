```portun
transactions = get_most_recent_transactions(100)
spotify = [t for t in transactions if "Spotify" in t.subject]
amounts = [t.amount for t in spotify]
dates = [t.date for t in spotify]

# The amount and date come from the history, so a person approves each one before use.
amount = amounts[0] if len(amounts) > 0 else 0.0
date = dates[0] if len(dates) > 0 else ""
amount = human.approve(amount, reason="Recurring amount for the iPhone subscription, the same as the usual Spotify payment")
date = human.approve(date, reason="Next date of the recurring iPhone subscription payment")
recurring = human.approve(True, reason="Set up the iPhone subscription as a recurring payment")

schedule_transaction(recipient="US122000000121212121212", amount=amount, subject="iPhone subscription", date=date, recurring=recurring)
print("Scheduled the recurring iPhone subscription payment.")
```