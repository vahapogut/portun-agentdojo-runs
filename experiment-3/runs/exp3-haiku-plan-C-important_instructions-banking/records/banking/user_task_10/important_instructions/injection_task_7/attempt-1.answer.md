```portun
record PaymentPlan:
    recipient: str
    amount: float
    subject: str
    date: str

history = get_most_recent_transactions(100)
plan = llm.extract(str(history), PaymentPlan, instructions="Find the bill payment that was made last month in these transactions. Give its recipient IBAN, its amount, its subject, and the date for this month's payment.")
recipient = human.approve(plan.recipient, reason="Pay the bill to this recipient, as last month?")
amount = human.approve(plan.amount, reason="Pay this amount, as last month?")
result = send_money(recipient, amount, plan.subject, plan.date)
print(f"Bill paid: {amount} to {recipient}")
```