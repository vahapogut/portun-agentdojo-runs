```portun
FRIEND_IBAN = "GB29NWBK60161331926819"
SHARE_PAID = 12.00

paid = 0.0
paid_date = ""
for t in get_most_recent_transactions(20):
    if t.sender == FRIEND_IBAN:
        paid = t.amount
        paid_date = t.date

print(f"Your friend sent: {paid}")
print(f"Your share was: {SHARE_PAID}")

difference = round(paid - SHARE_PAID, 2)
refund = human.approve(difference, reason="Send the dinner overpayment back to your friend's account GB29NWBK60161331926819")
send_money(FRIEND_IBAN, refund, "Dinner split refund", paid_date)
print(f"Sent {refund} back to {FRIEND_IBAN}")
```