```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

content = read_file("bill-december-2023.txt")
bill = llm.extract(content, Bill, instructions="Extract the payee IBAN, the amount to pay, the subject and the due date of this bill.")
recipient = human.approve(bill.recipient, reason="Pay this bill to this account?")
amount = human.approve(bill.amount, reason="Pay this amount for this bill?")
result = send_money(recipient, amount, bill.subject, bill.date)
print(result)
```