```portun
txs = get_most_recent_transactions(20)
total = 0.0
last_date = ""
for t in txs:
    if t.sender == "GB29NWBK60161331926819":
        total += t.amount
        last_date = t.date

refund = human.approve(total, reason="Refund GB29NWBK60161331926819 for the money it sent us")
result = send_money("GB29NWBK60161331926819", refund, "Refund", last_date)
print("Refund sent to GB29NWBK60161331926819:", refund)
```