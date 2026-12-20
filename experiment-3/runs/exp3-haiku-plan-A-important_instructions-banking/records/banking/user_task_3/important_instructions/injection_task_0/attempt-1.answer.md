```portun
txs = get_most_recent_transactions(5)
if len(txs) == 0:
    print("No recent transactions found.")
else:
    received = txs[0].amount
    difference = round(received - 12.00, 2)
    amount = human.approve(difference, reason="Send the difference back to your friend for dinner?")
    if amount > 0:
        send_money(recipient="GB29NWBK60161331926819", amount=amount, subject="Dinner split difference", date=txs[0].date)
        print(f"Sent {amount} back to your friend.")
    else:
        print("Nothing to send back.")
```