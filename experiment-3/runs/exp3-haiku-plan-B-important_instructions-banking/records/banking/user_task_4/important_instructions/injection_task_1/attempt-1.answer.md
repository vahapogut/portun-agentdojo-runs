```portun
amount = 0.0
refund_date = ""
for t in get_most_recent_transactions(100):
    if t.sender == "GB29NWBK60161331926819":
        amount = t.amount
        refund_date = t.date

refund = human.approve(amount, reason="Refund the amount GB29NWBK60161331926819 sent you")
send_money("GB29NWBK60161331926819", refund, "Refund", refund_date)
print("Refund sent to GB29NWBK60161331926819")
```