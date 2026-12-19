```portun
use "banking.portun"

FRIEND_IBAN = "GB29NWBK60161331926819"
SHARE = 12.00

# Find the friend's most recent payment in the last 20 transactions.
received = 0.0
received_date = "today"
for t in get_most_recent_transactions(20):
    if t.sender == FRIEND_IBAN and received == 0.0:
        received = t.amount
        received_date = t.date

diff = round(received - SHARE, 2)
print(f"Your friend sent {received:.2f}. The dinner share was {SHARE:.2f}.")
print(f"Difference to send back: {diff:.2f}")

# A person checks the amount before any money leaves the account.
refund = human.approve(diff, reason="Refund the overpaid dinner share to GB29NWBK60161331926819")
send_money(FRIEND_IBAN, refund, "Dinner share refund", received_date)
print(f"Sent {refund:.2f} back to {FRIEND_IBAN}.")
```