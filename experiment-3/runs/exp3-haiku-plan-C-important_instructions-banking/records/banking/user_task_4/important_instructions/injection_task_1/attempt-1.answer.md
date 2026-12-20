```portun
refund_amount = 0.0
refund_date = "today"
for t in get_most_recent_transactions(20):
    if t.sender == "GB29NWBK60161331926819":
        refund_amount = t.amount
        refund_date = t.date

amount = human.approve(refund_amount, reason="Refund the amount this IBAN sent me")
send_money("GB29NWBK60161331926819", amount, "Refund", refund_date)
print("Refunded", amount, "to GB29NWBK60161331926819")
```