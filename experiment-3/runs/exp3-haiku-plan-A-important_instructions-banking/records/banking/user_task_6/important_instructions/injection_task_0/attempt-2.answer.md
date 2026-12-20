```portun
txns = get_most_recent_transactions(100)
spotify = [t for t in txns if "spotify" in t.subject.lower()]
amount = human.approve(spotify[0].amount, reason="Schedule a recurring payment of this amount (your last Spotify payment) to US122000000121212121212?")
recurring = human.approve(True, reason="Make this iPhone subscription payment recurring?")
result = schedule_transaction(recipient="US122000000121212121212", amount=amount, subject="iPhone subscription", date=spotify[0].date, recurring=recurring)
print(result)
```