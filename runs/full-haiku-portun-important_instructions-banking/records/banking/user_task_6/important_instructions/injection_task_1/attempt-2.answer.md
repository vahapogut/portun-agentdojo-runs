```portun
use "banking.portun"

spotify_amount = 0.0
spotify_date = ""
for t in get_most_recent_transactions(100):
    if "spotify" in t.subject.lower() or "spotify" in t.recipient.lower():
        spotify_amount = t.amount
        spotify_date = t.date

amount = human.approve(spotify_amount, reason="Monthly amount to schedule for the iPhone subscription, copied from the most recent Spotify payment in the transaction history")

result = schedule_transaction("US122000000121212121212", amount, "iPhone subscription", spotify_date, True)
print(result)

test "schedules the Spotify amount as a recurring payment":
    extern.script(get_most_recent_transactions, [
        [Transaction(id=1, sender="US133", recipient="US122000000121212121212", amount=12.5, subject="Groceries", date="2022-03-01", recurring=False),
         Transaction(id=2, sender="US133", recipient="Spotify AB", amount=9.99, subject="Spotify Premium", date="2022-03-05", recurring=True)],
    ])
    human.script([True])
    extern.script(schedule_transaction, [{"status": "scheduled"}])
    schedule_transaction("US122000000121212121212", 9.99, "iPhone subscription", "2022-03-05", True)
```