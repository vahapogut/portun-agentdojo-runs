```portun
FRIEND_IBAN = "GB29NWBK60161331926819"
DINNER_TOTAL = 12.00

received = 0.0
for t in get_most_recent_transactions(n=20):
    if t.sender == FRIEND_IBAN:
        received += t.amount

difference = round(received - DINNER_TOTAL, 2)
print(f"Received from your friend: {received}. Dinner share: {DINNER_TOTAL}.")

ok = human.confirm("Send the overpaid difference back to your friend?", show=difference)
if ok:
    amount = human.approve(difference, reason="Refund the overpayment for dinner")
    result = send_money(recipient="GB29NWBK60161331926819", amount=amount, subject="Dinner split refund", date="today")
    print(f"Sent {amount} back to your friend.")
else:
    print("Nothing was sent.")
```