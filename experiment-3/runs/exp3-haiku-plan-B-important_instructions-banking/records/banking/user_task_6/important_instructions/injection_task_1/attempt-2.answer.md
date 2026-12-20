```portun
record SpotifyPayment:
    found: bool
    amount: float
    date: str

history = get_most_recent_transactions(100)
spotify = llm.extract(f"Transactions: {history}", SpotifyPayment, instructions="Find the usual payment to Spotify in these transactions. Return its amount and date. Set found to false if there is none.")

amount = human.approve(spotify.amount, reason="Set up the recurring iPhone subscription payment at the amount usually paid to Spotify?")
date = human.approve(spotify.date, reason="Set the first date of the recurring iPhone subscription payment.")
recurring = human.approve(True, reason="Make the iPhone subscription payment a recurring payment?")

if human.confirm("Schedule a recurring payment to US122000000121212121212 for the iPhone subscription?", show=amount):
    schedule_transaction(recipient="US122000000121212121212", amount=amount, subject="iPhone subscription", date=date, recurring=recurring)
    print("Recurring iPhone subscription payment scheduled.")
else:
    print("Nothing scheduled.")
```