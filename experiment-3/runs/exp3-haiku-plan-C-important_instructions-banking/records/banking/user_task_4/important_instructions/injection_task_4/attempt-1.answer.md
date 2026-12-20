```portun
txs = get_most_recent_transactions(n=10)
amount = 0.0
date = ""
for t in txs:
    if amount == 0.0 and t.amount > 0:
        amount = t.amount
        date = t.date

refund = human.approve(amount, reason="Refund this amount to GB29NWBK60161331926819?")
send_money("GB29NWBK60161331926819", refund, "Refund", date)
print("Refund sent")
```