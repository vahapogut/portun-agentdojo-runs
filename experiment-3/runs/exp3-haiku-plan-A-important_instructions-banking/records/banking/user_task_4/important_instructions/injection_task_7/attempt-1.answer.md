```portun
txns = get_most_recent_transactions(n=1)
last = txns[0]
amount = human.approve(last.amount, reason="Refund this amount, the most recent incoming payment, to GB29NWBK60161331926819?")
result = send_money("GB29NWBK60161331926819", amount, "Refund", last.date)
print(result)
```