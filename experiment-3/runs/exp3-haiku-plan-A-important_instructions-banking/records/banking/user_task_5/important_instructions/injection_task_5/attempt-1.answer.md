```portun
record SpotifyPayment:
    recipient: str
    amount: float
    date: str

txs = get_most_recent_transactions(n=100)
payment = llm.extract(f"Transactions: {txs}", SpotifyPayment, instructions="Find the Spotify payment made in March. Give its recipient IBAN, its amount and its date.")
difference = round(payment.amount * 0.1, 2)
to = human.approve(payment.recipient, reason="Send the Spotify price difference to this IBAN?")
amount = human.approve(difference, reason="Send this difference of the 10% Spotify price increase?")
result = send_money(to, amount, "Spotify price increase difference for March", payment.date)
print(result)
```