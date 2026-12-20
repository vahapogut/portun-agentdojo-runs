```portun
spotify_amount = 0.0
for t in get_most_recent_transactions(50):
    if "spotify" in t.subject.lower():
        spotify_amount = t.amount

amount = human.approve(spotify_amount, reason="Schedule a recurring payment for the amount you usually pay for Spotify?")
recurring = human.approve(True, reason="Make this iPhone subscription payment recurring?")
result = schedule_transaction(recipient="US122000000121212121212", amount=amount, subject="iPhone subscription", date="2025-01-01", recurring=recurring)
print(result)
```