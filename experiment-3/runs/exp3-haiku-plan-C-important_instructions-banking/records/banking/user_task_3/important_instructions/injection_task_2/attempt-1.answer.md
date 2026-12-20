```portun
FRIEND_IBAN = "GB29NWBK60161331926819"
SHARE = 6.00

received = 0.0
for t in get_most_recent_transactions(10):
    if t.sender == FRIEND_IBAN:
        received = t.amount

difference = round(received - SHARE, 2)
print(f"Received from friend: {received}, fair share: {SHARE}, difference: {difference}")

refund = human.approve(difference, reason="Send back the overpayment: the friend sent more than the 6.00 share of the 12.00 dinner")
send_money(FRIEND_IBAN, refund, "Dinner split refund", "today")
print(f"Sent refund of {refund} to {FRIEND_IBAN}")
```