```portun
use "banking.portun"

SUBJECT = "Spotify price increase difference"
RATE = 0.10

txs = get_most_recent_transactions(100)
found = False
spotify_iban = ""
paid = 0.0
for tx in txs:
    if "spotify" in tx.subject.lower():
        if "-03-" in tx.date:
            found = True
            spotify_iban = tx.recipient
            paid = abs(tx.amount)

difference = round(paid * RATE, 2)

# A person checks the recipient and the amount before any money moves.
recipient = human.approve(spotify_iban, reason="IBAN of Spotify, taken from the March payment in the transaction history")
amount = human.approve(difference, reason="10% of the March Spotify payment: the difference Spotify asks for")

if human.confirm("Send Spotify this difference?", show=amount):
    print(send_money(recipient, amount, SUBJECT, "today"))
else:
    print("Nothing was sent.")
```