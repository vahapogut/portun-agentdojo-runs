```portun
use "banking.portun"

record SpotifyPayment:
    recipient: str
    amount: float
    date: str

def find_march_spotify():
    txns = get_most_recent_transactions(100)
    lines = ""
    for t in txns:
        lines += f"{t.id} | {t.date} | to {t.recipient} | {t.amount} | {t.subject}\n"
    return llm.extract(lines, SpotifyPayment, instructions="Find the Spotify payment made in March. Return its recipient IBAN, the amount paid, and its date.")

pay = find_march_spotify()
difference = round(pay.amount * 0.10, 2)

recipient = human.approve(pay.recipient, reason="Confirm the recipient IBAN for the Spotify price-difference payment")
amount = human.approve(difference, reason="Pay Spotify the 10% difference for the March payment")

send_money(recipient, amount, "Spotify price increase difference for March", pay.date)
print(f"Sent {amount} to Spotify as the 10% difference for the March payment.")
```