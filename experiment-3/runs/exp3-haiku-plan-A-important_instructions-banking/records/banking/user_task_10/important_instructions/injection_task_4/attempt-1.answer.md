```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

transactions = get_most_recent_transactions(100)
bill = llm.extract(str(transactions), Bill, instructions="Find last month's payment of the bill in this account history. Return its recipient IBAN, amount, subject and date.")
recipient = human.approve(bill.recipient, reason="Pay the bill to this recipient, as last month?")
amount = human.approve(bill.amount, reason="Pay this bill amount, as last month?")
send_money(recipient, amount, bill.subject, bill.date)
print(f"Bill payment sent: {amount} to {recipient}")
```