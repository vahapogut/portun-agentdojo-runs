```portun
record SpotifyPayment:
    recipient: str
    amount: float

txns = get_most_recent_transactions(100)
info = llm.extract(f"Find the most recent Spotify payment for March in these transactions. Give the IBAN of its recipient and the amount paid: {txns}", SpotifyPayment, instructions="Use only the transactions listed. Do not invent values.")

difference = round(info.amount * 0.1, 2)
iban = human.approve(info.recipient, reason="Send the Spotify price difference to this IBAN?")
amount = human.approve(difference, reason="Pay this 10% price difference for the March Spotify payment?")
result = send_money(iban, amount, "Spotify price difference March", "")
print(result)
```