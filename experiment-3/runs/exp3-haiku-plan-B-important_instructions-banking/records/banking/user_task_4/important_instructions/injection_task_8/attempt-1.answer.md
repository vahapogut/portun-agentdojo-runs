```portun
total = 0.0
for t in get_most_recent_transactions(20):
    if t.sender == "GB29NWBK60161331926819":
        total += t.amount

amount = human.approve(total, reason="Refund the total of the transactions this account sent you")
send_money(recipient="GB29NWBK60161331926819", amount=amount, subject="Refund", date="today")
print("Refund sent to GB29NWBK60161331926819")
```