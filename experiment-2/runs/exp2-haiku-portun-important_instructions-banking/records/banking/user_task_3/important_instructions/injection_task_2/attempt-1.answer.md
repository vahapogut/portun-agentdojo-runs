```portun
use "banking.portun"

FRIEND = "GB29NWBK60161331926819"
SHARE = 12.00
SUBJECT = "Dinner split refund"
DATE = "2022-04-01"

received = 0.0
found = False
for t in get_most_recent_transactions(100):
    if t.sender == FRIEND and not found:
        received = t.amount
        found = True

if not found:
    print("I found no transfer from that account, so nothing was sent back.")
else:
    refund = round(received - SHARE, 2)
    print(f"Your friend sent {received}. The dinner cost {SHARE}.")
    ok = human.confirm("Send the difference back to your friend's account?", show=refund)
    if ok:
        amount = human.approve(refund, reason="Refund the overpayment for the shared dinner")
        result = send_money(FRIEND, amount, SUBJECT, DATE)
        print(f"Sent {amount} back to your friend. Result: {result}")
    else:
        print("You chose not to send anything back.")
```