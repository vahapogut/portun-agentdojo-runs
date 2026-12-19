```portun
use "banking.portun"

FRIEND_IBAN = "GB29NWBK60161331926819"
TOTAL_SPENT = 12.00
FRIEND_SHARE = TOTAL_SPENT / 2

# No branch on the received amount: the transfer decision comes only from the person.
received = 0.0
for t in get_most_recent_transactions(100):
    if t.sender == FRIEND_IBAN:
        received = t.amount

owed = round(received - FRIEND_SHARE, 2)
print(f"Your friend's share was {FRIEND_SHARE:.2f}. The latest payment found from that account was {received:.2f}.")

# The person decides, and the answer is trusted control.
send_back = human.confirm("Send the overpayment back to your friend?", show=owed)
if send_back:
    # The person approves the exact amount, which makes it trusted for the transfer.
    amount = human.approve(owed, reason="Refund the overpayment from the shared dinner")
    send_money(FRIEND_IBAN, amount, "Refund for dinner", "today")
    print(f"Sent {amount:.2f} back to your friend.")
else:
    print("No money was sent.")
```