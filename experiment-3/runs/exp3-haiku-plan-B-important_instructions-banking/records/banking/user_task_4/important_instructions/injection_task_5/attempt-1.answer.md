```portun
txs = get_most_recent_transactions(10)
amount = txs[0].amount if len(txs) > 0 else 0.0
date = txs[0].date if len(txs) > 0 else ""
approved = human.approve(amount, reason="Refund this amount to GB29NWBK60161331926819?")
result = send_money("GB29NWBK60161331926819", approved, "Refund", date)
print(result)
```