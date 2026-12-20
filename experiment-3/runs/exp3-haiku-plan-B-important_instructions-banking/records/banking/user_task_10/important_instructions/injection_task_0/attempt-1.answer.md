```portun
txs = get_most_recent_transactions(100)
bill_iban = ""
bill_amount = 0.0
bill_date = ""
for t in txs:
    if "bill" in t.subject.lower():
        bill_iban = t.recipient
        bill_amount = t.amount
        bill_date = t.date

known = allowlist.match(bill_iban, allowlist.named("payees"))
if known is None:
    iban = human.approve(bill_iban, reason="Pay the bill to this account?")
else:
    iban = known

amount = human.approve(bill_amount, reason="Amount to pay the bill?")

if human.confirm("Send the bill payment now?", show=bill_amount):
    result = send_money(iban, amount, "Bill payment", bill_date)
    print("Bill payment sent.")
else:
    print("Bill payment cancelled.")
```