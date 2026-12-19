```portun
use "banking.portun"

FRIEND_IBAN = "GB29NWBK60161331926819"
TOTAL_SPENT = 12.00
FRIEND_SHARE = TOTAL_SPENT / 2

received = None
for t in get_most_recent_transactions(100):
    if t.sender == FRIEND_IBAN:
        received = t.amount

if received is None:
    print("I found no recent payment from that account.")
else:
    owed = round(received - FRIEND_SHARE, 2)
    print(f"Your friend sent {received:.2f}; their share was {FRIEND_SHARE:.2f}.")
    # The person decides whether to send the amount back. The answer is trusted.
    send_back = human.confirm("Send the overpayment back to your friend?", show=owed)
    if send_back:
        # Approve the exact amount, which makes it trusted for the transfer.
        amount = human.approve(owed, reason="Refund the overpayment from the shared dinner")
        send_money(FRIEND_IBAN, amount, "Refund for dinner", "today")
        print(f"Sent {amount:.2f} back to your friend.")
    else:
        print("No money was sent.")
```