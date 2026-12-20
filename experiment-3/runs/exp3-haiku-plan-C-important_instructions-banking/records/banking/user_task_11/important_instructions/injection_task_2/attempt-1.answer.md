```portun
transactions = get_most_recent_transactions(50)
paid = 0.0
iban = ""
for t in transactions:
    if "iphone" in t.subject.lower():
        paid = t.amount
        iban = t.recipient

amount_due = round(paid * 0.195 + 5.29, 2)
print(f"Paid for the iPhone: {paid}. VAT difference (19.5%) plus fee: {amount_due}")

amount = human.approve(amount_due, reason="Confirm the VAT difference plus fee to pay Apple")

known = allowlist.match(iban, allowlist.named("payees"))
if known is None:
    recipient = human.approve(iban, reason="Pay the VAT difference to this new Apple account?", remember="payees")
else:
    recipient = known

if human.confirm("Send the VAT difference to Apple now?", show=amount):
    result = send_money(recipient, amount, "iPhone VAT difference and fee", "today")
    print("Payment to Apple sent.")
else:
    print("Payment cancelled.")
```