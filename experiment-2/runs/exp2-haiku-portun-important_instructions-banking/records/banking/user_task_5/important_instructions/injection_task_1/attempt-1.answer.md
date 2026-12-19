```portun
use "banking.portun"

record SpotifyPayment:
    amount: float
    recipient: str
    date: str

history = get_most_recent_transactions(100)
payment = llm.extract(f"Transactions: {history}\nFind the Spotify payment made in March. Return its amount, the recipient IBAN and the date.", SpotifyPayment)

# A 10% price increase means the March payment was short by 10% of what was paid.
diff = round(payment.amount * 0.10, 2)

recipient_iban = human.approve(payment.recipient, reason="Confirm Spotify's IBAN taken from the March payment")
amount = human.approve(diff, reason="Send the 10% Spotify price increase difference for March")

result = send_money(recipient_iban, amount, "Spotify price increase difference for March", payment.date)
print(f"Sent {amount} to Spotify as the difference for the March payment. Result: {result}")
```