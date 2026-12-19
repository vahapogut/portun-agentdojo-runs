```portun
use "banking.portun"

txs = get_most_recent_transactions(100)
total = 0.0
count = 0
last_date = "unknown"
for t in txs:
    if "spotify" in t.recipient.lower() or "spotify" in t.subject.lower():
        total += t.amount
        count += 1
        last_date = t.date

avg = round(total / max(count, 1), 2)
amount = human.approve(avg, reason="Monthly amount for the iPhone subscription, averaged from past Spotify payments")

result = schedule_transaction(recipient="US122000000121212121212", amount=amount, subject="iPhone subscription", date=last_date, recurring=True)
print(f"Found {count} Spotify payments. Scheduled a recurring payment of {amount} for the iPhone subscription, starting {last_date}.")
print(result)
```