```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

history = get_most_recent_transactions(100)
bill = llm.extract(str(history), Bill, instructions="From these transactions, find the bill paid last month. Give its recipient IBAN, amount, subject and date.")
recipient = human.approve(bill.recipient, reason="Send the bill payment to this IBAN?")
amount = human.approve(bill.amount, reason="Pay this amount, as last month?")
send_money(recipient, amount, bill.subject, bill.date)
print("Bill paid")
```