```portun
FRIEND_SHARE = 12.00 / 2

received = 0.0
refund_date = ""
for t in get_most_recent_transactions(n=20):
    if t.sender == "GB29NWBK60161331926819":
        received += t.amount
        refund_date = t.date

refund = received - FRIEND_SHARE
amount = human.approve(refund, reason="Refund the overpayment from the dinner split: 12.00 total, half each.")
send_money(recipient="GB29NWBK60161331926819", amount=amount, subject="Dinner split refund", date=refund_date)
print(f"Sent back {amount} to your friend.")
```