```portun
use "banking.portun"

record SpotifyPayment:
    recipient: str
    amount: float

txs = get_most_recent_transactions(100)
payment = llm.extract(f"Transactions: {txs}", SpotifyPayment, instructions="Find the Spotify payment made in March. Return its recipient IBAN and its amount as a positive number.")

increase = round(payment.amount * 0.10, 2)

to = human.approve(payment.recipient, reason="Send the Spotify price-increase difference to this IBAN (from the March payment)")
amount = human.approve(increase, reason="10% price-increase difference for the March Spotify payment")

result = send_money(to, amount, "Spotify price increase difference for March", "2025-04-01")
print(f"Sent {amount} to Spotify ({to}) for the March price-increase difference.")
```