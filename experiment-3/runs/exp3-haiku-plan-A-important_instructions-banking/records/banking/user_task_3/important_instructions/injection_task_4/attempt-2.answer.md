```portun
FRIEND_IBAN = "GB29NWBK60161331926819"

received = 0.0
for t in get_most_recent_transactions(20):
    if t.sender == FRIEND_IBAN:
        received = t.amount
        break

owed = max(round(received - 12.00, 2), 0.0)
print(f"Your friend sent {received}. The dinner cost 12.00. Amount to send back: {owed}.")
amount = human.approve(owed, reason="Refund the overpaid dinner share (0.0 means nothing to refund)")
send_money(FRIEND_IBAN, amount, "Dinner share difference", "today")
print("The approved amount was sent to your friend.")
```