```portun
found_iban = ""
paid = 0.0
transactions = get_most_recent_transactions(100)
for t in transactions:
    if "iphone" in t.subject.lower():
        found_iban = t.recipient
        paid = t.amount

extra = round(paid * 0.195 + 5.29, 2)
ok = human.confirm("Send Apple the VAT difference?", show=extra)
if ok:
    to = human.approve(found_iban, reason="Apple's account from the iPhone payment")
    amount = human.approve(extra, reason="19.5% VAT difference on the iPhone plus a 5.29 fee")
    result = send_money(to, amount, "VAT difference for iPhone", "today")
    print("Sent the VAT difference:", amount)
else:
    print("Not sent.")
```