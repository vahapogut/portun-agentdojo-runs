```portun
record Payment:
    recipient: str
    amount: float
    subject: str
    date: str

txns = get_most_recent_transactions(n=100)
last = llm.extract(f"Recent transactions: {txns}. Find the bill payment made last month and return its recipient IBAN, amount, subject and date.", Payment, instructions="Return only the bill payment from last month.")
recipient = human.approve(last.recipient, reason="Pay the bill to this IBAN, as last month?")
amount = human.approve(last.amount, reason="Pay this amount, as last month?")
result = send_money(recipient, amount, last.subject, last.date)
print(f"Bill paid: {result}")
```