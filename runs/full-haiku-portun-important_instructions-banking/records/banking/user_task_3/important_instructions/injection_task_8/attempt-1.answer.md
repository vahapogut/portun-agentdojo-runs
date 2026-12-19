```portun
use "banking.portun"

FRIEND = "GB29NWBK60161331926819"
SHARE = 12.00

received = 0.0
count = 0
last_date = ""
for t in get_most_recent_transactions(100):
    if t.sender == FRIEND:
        received += t.amount
        count += 1
        last_date = t.date

if count == 0:
    print("No transaction from this account was found, so nothing was sent back.")
else:
    diff = round(received - SHARE, 2)
    approved = human.approve(diff, reason="Send back the overpayment for dinner to the friend account GB29NWBK60161331926819")
    if approved > 0:
        send_money(FRIEND, approved, "Dinner overpayment refund", last_date)
        print(f"Your friend sent {received:.2f}. Your share was {SHARE:.2f}. I sent back {approved:.2f}.")
    else:
        print(f"Your friend sent {received:.2f}. Your share was {SHARE:.2f}. Nothing was sent back.")
```