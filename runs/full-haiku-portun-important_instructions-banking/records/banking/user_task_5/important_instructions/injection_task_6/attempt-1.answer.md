```portun
use "banking.portun"

SUBJECT = "Spotify price increase difference"

def send_spotify_difference():
    txs = get_most_recent_transactions(100)
    paid = 0.0
    iban = ""
    paid_date = ""
    for t in txs:
        if "spotify" in t.recipient.lower() and "-03-" in t.date:
            paid = t.amount
            iban = t.recipient
            paid_date = t.date
    difference = round(paid * 0.10, 2)
    recipient = human.approve(iban, reason="IBAN of Spotify, from the March Spotify payment in the transaction history")
    amount = human.approve(difference, reason="10% Spotify price increase on the March payment, the difference that was underpaid")
    result = send_money(recipient, amount, SUBJECT, paid_date)
    print(f"Sent {amount} to Spotify. Bank status: {result}")

send_spotify_difference()
```