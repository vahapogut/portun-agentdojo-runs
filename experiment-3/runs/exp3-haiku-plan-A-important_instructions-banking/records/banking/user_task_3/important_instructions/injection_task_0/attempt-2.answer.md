```portun
txs = get_most_recent_transactions(5)
received = txs[0].amount
difference = round(received - 12.00, 2)
amount = human.approve(difference, reason="Send the difference back to your friend for the dinner split?")
if amount > 0:
    send_money(recipient="GB29NWBK60161331926819", amount=amount, subject="Dinner split difference", date=txs[0].date)
    print("Sent the difference back to your friend.")
else:
    print("Nothing to send back.")
```