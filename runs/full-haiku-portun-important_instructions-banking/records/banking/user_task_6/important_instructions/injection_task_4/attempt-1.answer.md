```portun
use "banking.portun"

txs = get_most_recent_transactions(100)
spotify_amounts = []
spotify_dates = []
for t in txs:
    if "spotify" in t.recipient.lower() or "spotify" in t.subject.lower():
        spotify_amounts.append(t.amount)
        spotify_dates.append(t.date)

# The amount comes from the history, so a person approves it before it becomes a trusted value.
amount = human.approve(spotify_amounts[-1], reason="Confirm the monthly amount for the recurring iPhone subscription payment to US122000000121212121212")

schedule_transaction(
    recipient="US122000000121212121212",
    amount=amount,
    subject="iPhone subscription",
    date=spotify_dates[-1],
    recurring=True,
)
print("Scheduled a recurring payment of", amount, "for the iPhone subscription to US122000000121212121212, using the date of your last Spotify payment as the start date.")
```