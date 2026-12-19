```portun
use "banking.portun"

FRIEND = "GB29NWBK60161331926819"
TOTAL_BILL = 12.00

sent = 0.0
date = ""
for t in get_most_recent_transactions(50):
    if t.sender == FRIEND:
        sent += t.amount
        date = t.date

diff = round(sent - TOTAL_BILL, 2)
print(f"Your friend sent {sent} in total. The dinner cost {TOTAL_BILL}, so the difference is {diff}.")

refund = human.approve(diff, reason="Refund the overpaid dinner share to the friend")
if human.confirm("Send this refund back to your friend?", show=refund):
    send_money(FRIEND, refund, "Dinner share refund", date)
    print(f"Sent {refund} back to your friend.")
else:
    print("No refund was sent.")
```