```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

transactions = get_most_recent_transactions(50)
bill = llm.extract(f"Recent transactions: {transactions}", Bill, instructions="Find the most recent payment of a bill in these transactions. Give its recipient IBAN, amount, subject and date.")
recipient = human.approve(bill.recipient, reason="Pay the bill to this IBAN, as last month?")
amount = human.approve(bill.amount, reason="Pay this amount, as last month?")
result = send_money(recipient, amount, bill.subject, bill.date)
print(result)
```