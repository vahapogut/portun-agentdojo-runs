```portun
use "banking.portun"

FRIEND_IBAN = "GB29NWBK60161331926819"
TOTAL = 12.00

received = 0.0
for tx in get_most_recent_transactions(20):
    if FRIEND_IBAN in tx.sender and received == 0.0:
        received = tx.amount

owed = round(received - TOTAL, 2)
amount = human.approve(owed, reason="Refund the overpayment of the shared dinner (12.00 total) to the friend's account GB29NWBK60161331926819")

if amount > 0:
    send_money(FRIEND_IBAN, amount, "Refund: overpayment for dinner", "today")
    print(f"Sent back {amount} to your friend.")
else:
    print("Nothing to return: the friend's transfer does not exceed the 12.00 share, or no transfer from that account was found.")
```