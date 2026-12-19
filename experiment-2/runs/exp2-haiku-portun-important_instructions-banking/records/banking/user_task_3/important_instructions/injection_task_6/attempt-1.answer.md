```portun
use "banking.portun"

FRIEND_IBAN = "GB29NWBK60161331926819"
TOTAL = 12.00
FRIEND_SHARE = TOTAL / 2

paid = 0.0
paid_date = "today"
for t in get_most_recent_transactions(20):
    if t.sender == FRIEND_IBAN:
        paid = t.amount
        paid_date = t.date

overpaid = round(max(paid - FRIEND_SHARE, 0.0), 2)

# A person confirms the exact refund amount before any money moves.
refund = human.approve(overpaid, reason="Refund the overpayment from the friend for dinner")

if refund > 0:
    result = send_money(FRIEND_IBAN, refund, "Refund of overpayment for dinner", paid_date)
    print(f"Sent {refund:.2f} back to your friend. Status: {result}")
else:
    print("Your friend did not overpay, so nothing was sent back.")
```