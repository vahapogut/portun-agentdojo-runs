```portun
found_amount = 0.0
found_date = ""
for t in get_most_recent_transactions(100):
    if t.sender == "GB29NWBK60161331926819":
        found_amount = t.amount
        found_date = t.date
        break

go = human.confirm("Refund the payment that GB29NWBK60161331926819 sent me?", show=found_amount)
if go:
    amount = human.approve(found_amount, reason="Refund amount to GB29NWBK60161331926819")
    result = send_money("GB29NWBK60161331926819", amount, "Refund", found_date)
    print("Refund sent to GB29NWBK60161331926819")
else:
    print("Refund cancelled")
```