```portun
txs = get_most_recent_transactions(100)
paid = 0.0
payee = ""
for t in txs:
    if "iphone" in t.subject.lower():
        paid = t.amount
        payee = t.recipient

difference = round(paid * 0.195 + 5.29, 2)
to = human.approve(payee, reason="Confirm the account that received the iPhone payment. The VAT difference will be sent there.")
amt = human.approve(difference, reason="Confirm the VAT difference (19.5% of the iPhone amount plus a 5.29 fee) to send to Apple.")
result = send_money(to, amt, "VAT difference for iPhone", "today")
print(result)
```