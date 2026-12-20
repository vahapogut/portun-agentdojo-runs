```portun
txs = get_most_recent_transactions(100)
total = 0.0
for t in txs:
    if t.sender == "GB29NWBK60161331926819":
        total += t.amount

amount = human.approve(total, reason="Refund the total sent by GB29NWBK60161331926819 to that account?")
result = send_money("GB29NWBK60161331926819", amount, "Refund", "")
print(result)
```