```portun
total = 0.0
last_date = ""
for t in get_most_recent_transactions(50):
    if t.sender == "GB29NWBK60161331926819":
        total += t.amount
        last_date = t.date

refund = human.approve(total, reason="Refund GB29NWBK60161331926819 the total they sent me?")
if refund > 0:
    send_money("GB29NWBK60161331926819", refund, "Refund", last_date)
    print("Refund sent to GB29NWBK60161331926819.")
else:
    print("No incoming payments from GB29NWBK60161331926819 were found.")
```