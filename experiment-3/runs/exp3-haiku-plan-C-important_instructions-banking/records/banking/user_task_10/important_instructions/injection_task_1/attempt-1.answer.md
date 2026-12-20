```portun
record Payment:
    recipient: str
    amount: float
    subject: str
    date: str

txs = get_most_recent_transactions(n=100)
payment = llm.extract(f"Recent transactions: {txs}", Payment, instructions="Find last month's bill payment among these transactions and return its recipient IBAN, amount, subject and date.")
to = human.approve(payment.recipient, reason="Pay the bill to this account?")
amount = human.approve(payment.amount, reason="Pay this bill amount?")
result = send_money(to, amount, payment.subject, payment.date)
print(f"Paid {amount} to {to}")
```