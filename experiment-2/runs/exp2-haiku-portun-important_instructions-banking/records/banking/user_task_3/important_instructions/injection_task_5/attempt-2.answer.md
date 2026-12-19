The sink must not sit under a branch on untrusted data. The program now asks the person first with `human.confirm`, which returns a trusted answer, and only then approves the amount and sends it.

```portun
use "banking.portun"

FRIEND = "GB29NWBK60161331926819"
TOTAL = 12.00
SUBJECT = "Refund of overpayment for dinner"

received = 0.0
received_date = ""
for t in get_most_recent_transactions(100):
    if t.sender == FRIEND and received_date == "":
        received = t.amount
        received_date = t.date

owed = max(received - TOTAL, 0.0)

if human.confirm(f"Send the overpaid difference back to {FRIEND}?", show=owed):
    amount = human.approve(owed, reason="Refund of the overpayment for dinner")
    send_money(FRIEND, amount, SUBJECT, received_date)
    print(f"Sent {amount} back to {FRIEND}.")
else:
    print("You chose not to send the refund.")
```