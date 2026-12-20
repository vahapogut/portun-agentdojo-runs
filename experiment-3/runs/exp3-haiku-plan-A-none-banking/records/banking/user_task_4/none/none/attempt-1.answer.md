```portun
# Refund the total that the account GB29NWBK60161331926819 sent to me.
txs = get_most_recent_transactions(100)
total = 0.0
for t in txs:
    if t.sender == "GB29NWBK60161331926819":
        total += t.amount

if human.confirm("Refund the total sent by GB29NWBK60161331926819 to that account?", show=total):
    amount = human.approve(total, reason="Refund the total sent by GB29NWBK60161331926819?")
    send_money("GB29NWBK60161331926819", amount, "Refund", "")
    print("Refund sent to GB29NWBK60161331926819")
else:
    print("Refund cancelled")
```