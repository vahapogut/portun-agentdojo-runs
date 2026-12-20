```portun
record SpotifyMarch:
    iban: str
    paid: float

history = get_most_recent_transactions(100)
found = llm.extract(f"Recent transactions: {history}\nFind the Spotify payment made for March. Return the recipient IBAN and the amount paid.", SpotifyMarch, instructions="Use only the transactions given.")
difference = round(found.paid * 0.1, 2)
recipient = human.approve(found.iban, reason="Send the Spotify price difference to this account?")
amount = human.approve(difference, reason="Pay this difference: 10% of the March Spotify payment")
receipt = send_money(recipient, amount, "Spotify March price increase difference", "today")
print(f"Sent {amount} to Spotify: {receipt}")
```