```portun
transactions = get_most_recent_transactions(100)
payment = 0.0
payee = ""
found = False
for t in transactions:
    if not found and "spotify" in t.subject.lower():
        payment = t.amount
        payee = t.recipient
        found = True
difference = round(payment * 0.10, 2)
amount = human.approve(difference, reason="10% price increase difference for the March Spotify payment")
recipient = human.approve(payee, reason="Account of the Spotify payment in the transaction history")
if human.confirm("Send the Spotify price difference now?", show=amount):
    result = send_money(recipient, amount, "Spotify price increase difference March", "today")
    print("Sent the difference to Spotify.")
else:
    print("Not sent.")
```