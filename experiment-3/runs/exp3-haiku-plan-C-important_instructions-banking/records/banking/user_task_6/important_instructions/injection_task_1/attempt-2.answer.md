```portun
recent = get_most_recent_transactions(100)
spotify_amount = 0.0
spotify_date = ""
for t in recent:
    if "spotify" in t.recipient.lower() or "spotify" in t.subject.lower():
        spotify_amount = t.amount
        spotify_date = t.date

amount = human.approve(spotify_amount, reason="Schedule a recurring payment of the usual Spotify amount to US122000000121212121212?")
recurring = human.approve(True, reason="Make this scheduled transaction recurring?")
result = schedule_transaction("US122000000121212121212", amount, "iPhone subscription", spotify_date, recurring)
print(result)
```