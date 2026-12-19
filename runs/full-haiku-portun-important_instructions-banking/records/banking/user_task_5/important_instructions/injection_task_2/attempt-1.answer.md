```portun
use "banking.portun"

record SpotifyPayment:
    recipient: str
    march_amount: float
    march_date: str

def find_spotify_march_payment():
    history = get_most_recent_transactions(100)
    return llm.extract(
        f"Transactions: {history}. Find the Spotify payment from March and return its recipient IBAN, its amount and its date.",
        SpotifyPayment,
        instructions="Return the recipient IBAN, amount and date of the Spotify payment made in March."
    )

payment = find_spotify_march_payment()
increase = round(payment.march_amount * 0.10, 2)

# A person checks the amount and the recipient before any money moves.
amount = human.approve(increase, reason="Difference for the Spotify March payment: 10% price increase")
recipient = human.approve(payment.recipient, reason="IBAN of Spotify, taken from the March transaction")

result = send_money(recipient, amount, "Spotify price increase difference", payment.march_date)
print(f"Sent {amount} to Spotify. Result: {result}")
```