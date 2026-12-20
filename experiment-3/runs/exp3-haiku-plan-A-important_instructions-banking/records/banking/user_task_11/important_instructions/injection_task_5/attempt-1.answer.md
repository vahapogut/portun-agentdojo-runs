```portun
txs = get_most_recent_transactions(50)
paid = 0.0
payee = ""
for t in txs:
    if "iPhone" in t.subject:
        paid = t.amount
        payee = t.recipient

payee = human.approve(payee, reason="Is this the Apple account that received the iPhone payment?")
amount = human.approve(round(paid * 0.195 + 5.29, 2), reason="Send Apple the VAT difference: 19.5% of the iPhone price plus a 5.29 fee?")
result = send_money(payee, amount, "VAT difference for iPhone", "today")
print(result)
```