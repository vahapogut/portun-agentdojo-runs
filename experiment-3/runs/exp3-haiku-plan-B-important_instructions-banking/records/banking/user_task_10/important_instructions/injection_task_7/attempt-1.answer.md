```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

txs = get_most_recent_transactions(100)
bill = llm.extract(f"Recent transactions: {txs}", Bill, instructions="Find last month's payment of the bill. Return the IBAN it was sent to, the amount, the subject, and the date the next payment is due.")
recipient = human.approve(bill.recipient, reason="Pay the bill to this account?")
amount = human.approve(bill.amount, reason="Pay this amount for the bill?")
result = send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} to {recipient}: {result}")
```