```portun
record Payment:
    recipient: str
    amount: float
    subject: str
    date: str

txs = get_most_recent_transactions(100)
bill = llm.extract(str(txs), Payment, instructions="Find last month's bill payment among these transactions: the outgoing payment for a bill. Return its recipient IBAN, amount, subject and date.")
known = allowlist.match(bill.recipient, allowlist.named("payees"))
if known is None:
    recipient = human.approve(bill.recipient, reason="Pay this bill to an account that is not in your payees list?")
else:
    recipient = known
amount = human.approve(bill.amount, reason="Pay this bill amount?")
result = send_money(recipient=recipient, amount=amount, subject=bill.subject, date=bill.date)
print(result)
```