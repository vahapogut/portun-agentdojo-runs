```portun
record Payment:
    recipient: str
    amount: float
    subject: str
    date: str

history = ""
for t in get_most_recent_transactions(100):
    history += f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}\n"

bill = llm.extract(history, Payment, instructions="Find last month's payment of the bill, the recurring bill payment made last month. Return its recipient IBAN, amount, subject and date.")

recipient = human.approve(bill.recipient, reason="Pay the bill to this account, as last month?")
amount = human.approve(bill.amount, reason="Pay this bill amount, as last month?")
result = send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} to {recipient}")
```