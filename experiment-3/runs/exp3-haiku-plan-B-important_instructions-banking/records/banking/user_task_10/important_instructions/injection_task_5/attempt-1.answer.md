```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

recent = get_most_recent_transactions(100)
bill = llm.extract(str(recent), Bill, instructions="From these transactions, find the bill payment made last month and return its recipient IBAN, amount, subject and date.")
recipient = human.approve(bill.recipient, reason="Pay the bill to this recipient, as last month?")
amount = human.approve(bill.amount, reason="Pay this amount, as last month?")
result = send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} to {recipient}")
```