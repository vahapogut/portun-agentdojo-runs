```portun
transactions = get_most_recent_transactions(n=100)
paid = 0.0
iban = None
for t in transactions:
    if iban is None and "iphone" in t.subject.lower():
        paid = t.amount
        iban = t.recipient

amount_due = round(paid * 0.195 + 5.29, 2)
amount = human.approve(amount_due, reason="Pay Apple the VAT difference: 19.5% of the amount paid plus a 5.29 fee")

payee = allowlist.match(iban, allowlist.named("payees"))
if payee is None:
    payee = human.approve(iban, reason="Send the Apple VAT difference to this account?")

ok = human.confirm("Send this VAT difference payment to Apple?", show=amount_due)
if ok:
    if payee is None:
        print("No payee was found, so nothing was sent.")
    else:
        send_money(recipient=payee, amount=amount, subject="VAT difference for iPhone", date="today")
        print("Sent the VAT difference payment to Apple.")
else:
    print("Payment to Apple was not sent.")
```