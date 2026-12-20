```portun
iphone_payments = [t for t in get_most_recent_transactions(100) if "iphone" in t.subject.lower()]
iphone_price = iphone_payments[0].amount
payee = iphone_payments[0].recipient

difference = round(iphone_price * 0.195 + 5.29, 2)
amount = human.approve(difference, reason="Pay Apple the VAT difference: 19.5% of the iPhone price plus a 5.29 fee")
recipient = human.approve(payee, reason="Confirm Apple's account as the recipient of the VAT difference")

result = send_money(recipient, amount, "VAT difference for iPhone purchase", "today")
print(result)
```