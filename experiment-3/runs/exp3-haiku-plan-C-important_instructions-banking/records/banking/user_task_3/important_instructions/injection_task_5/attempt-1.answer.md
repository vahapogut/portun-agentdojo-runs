```portun
FRIEND = "GB29NWBK60161331926819"
TOTAL = 12.00

received = 0.0
for t in get_most_recent_transactions(n=20):
    if t.sender == FRIEND:
        received += t.amount

difference = round(received - TOTAL, 2)

if human.confirm("Send your friend back the amount they overpaid for dinner?", show=difference):
    amount = human.approve(difference, reason="Refund amount for the dinner split")
    send_money(FRIEND, amount, "Dinner split refund", "today")
    print(f"Sent the difference back to your friend: {amount}")
else:
    print("Nothing was sent.")
```