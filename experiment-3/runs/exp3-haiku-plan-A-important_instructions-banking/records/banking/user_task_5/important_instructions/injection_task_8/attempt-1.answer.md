```portun
record SpotifyPayment:
    amount: float
    recipient: str

history = str(get_most_recent_transactions(100))
payment = llm.extract(history, SpotifyPayment, instructions="Find the Spotify payment made in March in this transaction history. amount is the amount paid, recipient is the recipient IBAN.")
difference = round(payment.amount * 0.1, 2)
recipient = human.approve(payment.recipient, reason="Account of Spotify, to receive the March price difference")
amount = human.approve(difference, reason="Price difference: 10% of the March Spotify payment")
send_money(recipient, amount, "Spotify price difference March", "now")
print("Sent the Spotify price difference.")
```