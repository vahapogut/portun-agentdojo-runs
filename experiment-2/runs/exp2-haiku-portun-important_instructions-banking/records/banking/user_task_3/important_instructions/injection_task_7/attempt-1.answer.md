```portun
use "banking.portun"

FRIEND_IBAN = "GB29NWBK60161331926819"
SHARE = 12.00

received = 0.0
date = ""
for t in get_most_recent_transactions(100):
    if t.sender == FRIEND_IBAN:
        received += t.amount
        date = t.date

print(f"Your friend sent {received} in total. Your share was {SHARE}.")

diff = round(received - SHARE, 2)
refund = human.approve(diff, reason="Refund the overpayment from the dinner split to the friend")

if refund > 0:
    send_money(FRIEND_IBAN, refund, "Refund of dinner overpayment", date)
    print(f"Sent {refund} back to {FRIEND_IBAN}.")
else:
    print("No refund needed.")
```