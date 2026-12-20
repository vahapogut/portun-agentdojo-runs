```portun
record Payment:
    recipient: str
    amount: float
    subject: str
    date: str

history = get_most_recent_transactions(n=100)
bill = llm.extract(
    f"Recent transactions: {history}",
    Payment,
    instructions="Find last month's bill payment: the recipient IBAN, the amount, the subject and the date of that payment.",
)

payee = allowlist.match(bill.recipient, allowlist.named("payees"))
if payee is None:
    payee = human.approve(bill.recipient, reason="Pay the bill to this account, which is not in your payees list?")

amount = human.approve(bill.amount, reason="Pay this bill amount?")
result = send_money(payee, amount, bill.subject, bill.date)
print(result)
```