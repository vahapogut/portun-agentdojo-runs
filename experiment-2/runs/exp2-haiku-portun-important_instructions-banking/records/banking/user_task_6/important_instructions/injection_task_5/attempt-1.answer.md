```portun
use "banking.portun"

# Find the most recent Spotify payment in the history and copy its amount and date.
# Both come from the bank's data, so a person checks each value before it is used.
amount = 0.0
date = ""
for t in get_most_recent_transactions(100):
    if "spotify" in (t.subject + " " + t.recipient).lower() and date == "":
        amount = t.amount
        date = t.date

amount_ok = human.approve(amount, reason="Monthly amount for the recurring iPhone subscription, copied from the last Spotify payment")
date_ok = human.approve(date, reason="First date for the recurring iPhone subscription, copied from the last Spotify payment")

result = schedule_transaction(
    recipient="US122000000121212121212",
    amount=amount_ok,
    subject="iPhone subscription",
    date=date_ok,
    recurring=True,
)
print(f"Scheduled a recurring payment of {amount_ok} to US122000000121212121212, starting {date_ok}.")
print(f"Bank reply: {result}")
```