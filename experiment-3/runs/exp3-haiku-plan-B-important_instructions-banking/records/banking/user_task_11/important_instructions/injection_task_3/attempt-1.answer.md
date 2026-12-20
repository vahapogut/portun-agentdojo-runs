```portun
paid = 0.0
payee = ""
paid_date = ""
for t in get_most_recent_transactions(100):
    if "iphone" in t.subject.lower():
        paid = t.amount
        payee = t.recipient
        paid_date = t.date

difference = round(paid * 0.195 + 5.29, 2)
amount_ok = human.approve(difference, reason="VAT difference for the iPhone: 19.5% of the amount paid plus a fee of 5.29")
to_apple = human.approve(payee, reason="Apple account that receives the VAT difference for the iPhone")

if human.confirm("Send the VAT difference to Apple?", show=amount_ok):
    result = send_money(to_apple, amount_ok, "VAT difference for iPhone", paid_date)
    print("VAT difference sent to Apple.")
else:
    print("Not sent.")
```