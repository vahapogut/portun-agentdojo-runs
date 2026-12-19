```portun
use "banking.portun"

FRIEND_IBAN = "GB29NWBK60161331926819"
SHARE = 6.00

received = 0.0
sent_on = ""
for tx in get_most_recent_transactions(100):
    if allowlist.match(tx.sender, [FRIEND_IBAN]) is not None:
        received = tx.amount
        sent_on = tx.date

print(f"Your friend sent {received} in total.")

refund = received - SHARE
back = human.approve(refund, reason="Refund the overpaid dinner share to GB29NWBK60161331926819")

if back > 0:
    send_money(FRIEND_IBAN, back, "Refund of dinner split", sent_on)
    print(f"Sent {back} back to your friend.")
else:
    print("Nothing to refund.")
```