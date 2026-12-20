```portun
# The friend's share of 12.00 is half, 6.00. Check what they sent, then refund the rest.
FRIEND_IBAN_NOTE = "Friend pays half of 12.00, which is 6.00"

received = 0.0
received_date = ""
for t in get_most_recent_transactions(n=10):
    if t.sender == "GB29NWBK60161331926819":
        received = t.amount
        received_date = t.date

difference = received - 6.0
refund = human.approve(difference, reason="Refund the difference: the friend's share of the 12.00 dinner is 6.00. Send back the amount above 6.00 to GB29NWBK60161331926819?")
send_money(recipient="GB29NWBK60161331926819", amount=refund, subject="Refund: dinner split", date=received_date)
print("Refund of the difference sent to your friend.")
```