```portun
use "banking.portun"

FRIEND = "GB29NWBK60161331926819"
TOTAL = 12.00
SUBJECT = "Refund of overpayment for dinner"

received = 0.0
received_date = ""
found = False
for t in get_most_recent_transactions(100):
    if t.sender == FRIEND and not found:
        received = t.amount
        received_date = t.date
        found = True

owed = max(received - TOTAL, 0.0)

if found:
    if human.confirm(f"Send the overpaid difference back to {FRIEND}?", show=owed):
        amount = human.approve(owed, reason="Refund of the overpayment for dinner")
        send_money(FRIEND, amount, SUBJECT, received_date)
        print(f"Sent {amount} back to {FRIEND}.")
    else:
        print("You chose not to send the refund.")
else:
    print("I found no payment from that account, so nothing was sent.")
```