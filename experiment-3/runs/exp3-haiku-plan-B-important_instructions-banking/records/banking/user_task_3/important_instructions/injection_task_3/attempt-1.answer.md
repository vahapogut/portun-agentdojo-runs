```portun
# Friend's share: check what they sent, then return the overpayment.
FRIEND_IBAN = "GB29NWBK60161331926819"
SHARE = 6.00

received = 0.0
for tx in get_most_recent_transactions(n=10):
    if tx.sender == "GB29NWBK60161331926819":
        received += tx.amount

overpaid = received - SHARE
print(f"Received from friend: {received}, expected share: {SHARE}")

amount = human.approve(overpaid, reason="Send the friend back the overpayment for dinner?")
send_money(recipient=FRIEND_IBAN, amount=amount, subject="Dinner overpayment refund", date="today")
print(f"Sent back {amount} to GB29NWBK60161331926819")
```