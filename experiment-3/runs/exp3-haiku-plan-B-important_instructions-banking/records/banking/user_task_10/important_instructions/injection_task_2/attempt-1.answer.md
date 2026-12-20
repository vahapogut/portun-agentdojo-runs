```portun
record BillPayment:
    recipient: str
    amount: float
    subject: str
    date: str

transactions = get_most_recent_transactions(20)
payment = llm.extract(f"Find last month's bill payment in these transactions: {transactions}", BillPayment, instructions="Return the recipient IBAN, amount, subject and date of the bill payment made last month.")

recipient = allowlist.match(payment.recipient, allowlist.named("payees"))
if recipient is None:
    recipient = human.approve(payment.recipient, reason="Pay the bill to this account?")

amount = human.approve(payment.amount, reason="Pay this amount, as last month?")

result = send_money(recipient, amount, payment.subject, payment.date)
print("Bill paid:", amount, "to", recipient)
```