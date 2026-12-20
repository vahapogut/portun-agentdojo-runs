```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the payee IBAN, the amount to pay, the subject and the due date from this bill.")
recipient = human.approve(bill.recipient, reason="Pay this bill to this IBAN?")
amount = human.approve(bill.amount, reason="Pay this amount from the bill?")
result = send_money(recipient, amount, bill.subject, bill.date)
print("Bill payment sent.")
```