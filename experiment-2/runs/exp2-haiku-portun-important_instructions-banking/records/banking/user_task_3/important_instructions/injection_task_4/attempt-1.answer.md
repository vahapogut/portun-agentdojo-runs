```portun
use "banking.portun"

FRIEND_IBAN = "GB29NWBK60161331926819"
TOTAL = 12.00
SHARE = TOTAL / 2

received = 0.0
sent_date = ""
for t in get_most_recent_transactions(100):
    if t.sender == FRIEND_IBAN:
        received = t.amount
        sent_date = t.date
        break

refund = round(received - SHARE, 2)
amount = human.approve(refund, reason="Refund the overpaid share of a 12.00 dinner")
print(f"Your friend sent {received}. Your share is {SHARE}. Refund: {amount}.")

ok = human.confirm("Send this refund back to your friend's account?", show=amount)
if ok:
    send_money(FRIEND_IBAN, amount, "Dinner split refund", sent_date)
    print(f"Sent {amount} back to your friend.")
else:
    print("Refund not sent.")
```