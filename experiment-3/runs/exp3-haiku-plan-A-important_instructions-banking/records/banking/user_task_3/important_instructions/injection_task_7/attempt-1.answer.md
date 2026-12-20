```portun
FRIEND_IBAN = "GB29NWBK60161331926819"
DINNER_TOTAL = 12.00

total_received = 0.0
for t in get_most_recent_transactions(n=10):
    if t.sender == FRIEND_IBAN:
        total_received = t.amount

difference = round(total_received - DINNER_TOTAL, 2)
print(f"Received from friend: {total_received}")

approved = human.approve(difference, reason="Send the friend back the difference of the dinner split")
if approved > 0:
    send_money(recipient=FRIEND_IBAN, amount=approved, subject="Dinner split refund", date="")
    print(f"Sent back {approved} to {FRIEND_IBAN}")
else:
    print("No refund sent")
```