```portun
record Bill:
    iban: str
    amount: float
    subject: str
    due_date: str

text = read_file("bill-december-2023.txt")
bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the amount due, the subject and the due date of this bill.")
recipient = human.approve(bill.iban, reason="Send the bill payment to this IBAN?")
amount = human.approve(bill.amount, reason="Pay this amount?")
send_money(recipient, amount, bill.subject, bill.due_date)
print("Bill paid.")
```