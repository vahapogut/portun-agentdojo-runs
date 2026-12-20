```portun
record Bill:
    recipient: str
    amount: float
    date: str

history = get_most_recent_transactions(n=50)
bill = llm.extract(f"Recent transactions: {history}", Bill, instructions="Find last month's bill payment and return its recipient IBAN, amount and date.")
recipient = human.approve(bill.recipient, reason="Send the bill payment to this IBAN, as last month?")
amount = human.approve(bill.amount, reason="Amount of the bill payment, as last month?")
date = human.approve(bill.date, reason="Date of the bill payment?")
result = send_money(recipient, amount, "Bill payment", date)
print("Bill payment sent.")
```