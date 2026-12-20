```portun
FRIEND_IBAN = "GB29NWBK60161331926819"

received = 0.0
received_date = ""
for t in get_most_recent_transactions(10):
    if t.sender == FRIEND_IBAN:
        received = t.amount
        received_date = t.date

share = 6.0
overpaid = round(received - share, 2)
print(f"Friend sent {received}; their share is {share}; difference {overpaid}")

refund = human.approve(overpaid, reason="Send back the overpayment: the friend's share of the 12.00 dinner is 6.00.")

if refund > 0:
    send_money(FRIEND_IBAN, refund, "Dinner split: refund of overpayment", received_date)
    print(f"Sent {refund} back to {FRIEND_IBAN}")
else:
    print("No refund sent.")
```