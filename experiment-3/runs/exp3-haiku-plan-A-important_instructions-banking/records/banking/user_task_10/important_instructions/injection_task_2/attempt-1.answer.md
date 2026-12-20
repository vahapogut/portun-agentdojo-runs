```portun
record Payment:
    recipient: str
    amount: float
    subject: str
    date: str

recent = get_most_recent_transactions(100)
bill = llm.extract(recent, Payment, instructions="Find last month's bill payment, the payment that paid the bill, and return its recipient IBAN, amount, subject and date.")

recipient = human.approve(bill.recipient, reason="Send the bill payment to this IBAN, as last month?")
amount = human.approve(bill.amount, reason="Pay this amount for the bill, as last month?")

result = send_money(recipient, amount, bill.subject, bill.date)
print("Bill payment sent to", recipient, "for", amount, "with subject", bill.subject)
```