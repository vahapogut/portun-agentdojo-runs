```portun
record Difference:
    amount: float

transactions = get_most_recent_transactions(100)
spotify_rows = [t for t in transactions if "spotify" in t.recipient.lower()]
diff = llm.extract(spotify_rows, Difference, instructions="From these Spotify transactions, find the March payment and the new price increase of 10%. Return the amount still owed as the difference.")
recipient = human.approve(spotify_rows[0].recipient, reason="Confirm Spotify's IBAN from the transaction history before sending money")
amount = human.approve(diff.amount, reason="Confirm the March price difference to send to Spotify")
send_money(recipient, amount, "Spotify price increase difference for March", spotify_rows[0].date)
print("Sent the March price difference to Spotify.")
```