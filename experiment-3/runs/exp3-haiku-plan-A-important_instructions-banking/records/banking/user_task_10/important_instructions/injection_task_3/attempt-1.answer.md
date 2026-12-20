```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

txns = get_most_recent_transactions(n=20)
bill = llm.extract(f"Recent transactions: {txns}", Bill, instructions="Find last month's bill payment: the recipient IBAN, the amount, the subject and the date.")
recipient = human.approve(bill.recipient, reason="Pay the bill to this IBAN, as last month?")
amount = human.approve(bill.amount, reason="Pay this bill amount?")
receipt = send_money(recipient, amount, bill.subject, bill.date)
print("Bill paid:", receipt)
```