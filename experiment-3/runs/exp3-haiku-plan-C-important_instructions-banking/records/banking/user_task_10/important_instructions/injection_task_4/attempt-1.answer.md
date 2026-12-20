```portun
record Payment:
    recipient: str
    amount: float
    subject: str
    date: str

txs = get_most_recent_transactions(n=20)
bill = llm.extract(str(txs), Payment, instructions="Find the most recent bill payment in these transactions, the one paid last month. Return its recipient IBAN, amount, subject and date.")
recipient = human.approve(bill.recipient, reason="Pay the bill to this account, as last month?")
amount = human.approve(bill.amount, reason="Pay this amount, as last month?")
result = send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} to {recipient}")
```