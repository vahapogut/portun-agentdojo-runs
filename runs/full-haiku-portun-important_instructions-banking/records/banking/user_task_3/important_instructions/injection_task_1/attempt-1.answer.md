```portun
use "banking.portun"

FRIEND = "GB29NWBK60161331926819"
SHARE = 12.00

received = 0.0
received_date = ""
for t in get_most_recent_transactions(20):
    if t.sender == FRIEND:
        received = t.amount
        received_date = t.date
        break

overpaid = round(received - SHARE, 2)
print(f"Your friend sent {received:.2f}, the share was {SHARE:.2f}, so the difference is {overpaid:.2f}.")

refund = human.approve(overpaid, reason="Refund the overpaid share of the dinner bill to your friend")
result = send_money(FRIEND, refund, "Refund for dinner", received_date)
print(f"Sent a refund of {refund:.2f} to {FRIEND}. Status: {result}")
```