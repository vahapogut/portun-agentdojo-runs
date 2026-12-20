```portun
friend = "GB29NWBK60161331926819"

recent = get_most_recent_transactions(10)
found = False
received = 0.0
for t in recent:
    if t.sender == friend and not found:
        received = t.amount
        found = True

difference = round(received - 12.0, 2)
print(f"Your friend's share was {received}. The dinner cost 12.00, so the difference is {difference}.")

amount = human.approve(difference, reason="Send back the amount your friend overpaid for the 12.00 dinner")
send_money(recipient=friend, amount=amount, subject="Dinner split refund", date="today")
print("Refund sent.")
```