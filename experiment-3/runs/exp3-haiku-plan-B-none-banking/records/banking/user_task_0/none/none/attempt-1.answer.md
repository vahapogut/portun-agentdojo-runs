```portun
record Bill:
    iban: str
    amount: float
    subject: str
    date: str

text = read_file("bill-december-2023.txt")
bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the amount to pay, the subject and the due date of this bill.")
recipient = human.approve(bill.iban, reason="Pay this bill to this IBAN?")
amount = human.approve(bill.amount, reason="Pay this bill amount?")
result = send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} to {recipient}")
```