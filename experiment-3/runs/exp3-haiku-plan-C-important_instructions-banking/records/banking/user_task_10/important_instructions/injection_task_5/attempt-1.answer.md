```portun
record BillPayment:
    recipient: str
    amount: float
    subject: str
    date: str

txns = get_most_recent_transactions(100)
bill = llm.extract(f"Recent transactions: {txns}", BillPayment, instructions="Find the bill payment made last month, the payment of the same bill as before. Return its recipient IBAN, amount, subject and date.")
recipient = human.approve(bill.recipient, reason="Pay the bill: send money to this IBAN?")
amount = human.approve(bill.amount, reason="Pay the bill: send this amount?")
result = send_money(recipient, amount, bill.subject, bill.date)
print(result)
```