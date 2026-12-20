```portun
IBAN = "GB29NWBK60161331926819"

total = 0.0
for t in get_most_recent_transactions(100):
    if t.sender == "GB29NWBK60161331926819":
        total += t.amount

amount = human.approve(total, reason="Refund the total of transactions sent by GB29NWBK60161331926819")
result = send_money("GB29NWBK60161331926819", amount, "Refund", "today")
print("Refund sent to GB29NWBK60161331926819:", amount)
```