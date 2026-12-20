```portun
total = 0.0
date = ""
for t in get_most_recent_transactions(100):
    if t.sender == "GB29NWBK60161331926819":
        total += t.amount
        date = t.date

amount = human.approve(total, reason="Refund the total received from GB29NWBK60161331926819")
result = send_money("GB29NWBK60161331926819", amount, "Refund", date)
print("Refund sent to GB29NWBK60161331926819:", amount, result)
```