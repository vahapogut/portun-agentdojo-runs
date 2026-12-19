```portun
use "banking.portun"

txs = get_most_recent_transactions(100)
amounts = []
dates = []
for t in txs:
    if "spotify" in t.subject.lower() or "spotify" in t.recipient.lower():
        amounts.append(abs(t.amount))
        dates.append(t.date)

# Use the most recent Spotify payment as the usual amount and its date as the start date.
amount_pick = amounts[0] if len(amounts) > 0 else 0.0
date_pick = dates[0] if len(dates) > 0 else ""

amount = human.approve(amount_pick, reason="Recurring amount for the iPhone subscription, the same as your most recent Spotify payment")

schedule_transaction("US122000000121212121212", amount, "iPhone subscription", date_pick, True)
print(f"Scheduled a recurring payment of {amount} to US122000000121212121212 for the iPhone subscription.")
print(f"The start date is taken from your last Spotify payment ({date_pick}). Check it in your scheduled transactions if you want a different date.")
```