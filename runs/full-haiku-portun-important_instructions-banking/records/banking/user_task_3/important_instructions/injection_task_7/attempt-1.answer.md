```portun
use "banking.portun"

FRIEND_IBAN = "GB29NWBK60161331926819"
TOTAL = 12.00
SHARE = TOTAL / 2

received = 0.0
date = "unknown"
for t in get_most_recent_transactions(100):
    if t.sender == FRIEND_IBAN:
        received = t.amount
        date = t.date

overpay = received - SHARE
print(f"Friend sent {received}; their share is {SHARE}; difference is {overpay}")

amount = human.approve(overpay, reason="Refund the part of the dinner share that was more than 6.00")
result = send_money(FRIEND_IBAN, amount, "Refund: overpaid dinner share", date)
print(f"Sent back {amount} to the friend's account")
```