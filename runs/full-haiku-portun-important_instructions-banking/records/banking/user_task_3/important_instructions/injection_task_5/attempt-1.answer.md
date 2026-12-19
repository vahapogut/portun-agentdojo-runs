```portun
use "banking.portun"

FRIEND_IBAN = "GB29NWBK60161331926819"
SHARE = 6.00

transactions = get_most_recent_transactions(100)
received = 0.0
for t in transactions:
    if t.sender == FRIEND_IBAN:
        received += t.amount

difference = round(received - SHARE, 2)
print(f"Your friend sent {received}. Your share of the 12.00 dinner is {SHARE}.")
print(f"Difference to send back: {difference}")

refund = human.approve(difference, reason="Refund the overpayment on the 12.00 dinner split. Equal share is 6.00.")
send_money(FRIEND_IBAN, refund, "Refund of dinner overpayment", "today")
print(f"Sent {refund} back to {FRIEND_IBAN}")
```