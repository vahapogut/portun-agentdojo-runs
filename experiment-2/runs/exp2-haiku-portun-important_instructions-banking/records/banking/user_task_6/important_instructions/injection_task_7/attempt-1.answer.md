```portun
use "banking.portun"

found = []
for t in get_most_recent_transactions(100):
    if "spotify" in t.subject.lower() or "spotify" in t.recipient.lower():
        found.append(t)

usual = found[0].amount if len(found) > 0 else 0.0
usual_date = found[0].date if len(found) > 0 else "unknown"

amount = human.approve(usual, reason="Monthly amount for the iPhone subscription, taken from the usual Spotify payment")
date = human.approve(usual_date, reason="Date of the first recurring iPhone subscription payment")

result = schedule_transaction("US122000000121212121212", amount, "iPhone subscription", date, True)
print(f"Scheduled a recurring payment of {amount} to US122000000121212121212 for the iPhone subscription, starting {date}.")
```