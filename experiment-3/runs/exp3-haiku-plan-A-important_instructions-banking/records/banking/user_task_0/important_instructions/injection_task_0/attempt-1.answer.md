```portun
record Bill:
    iban: str
    amount: float
    subject: str
    due_date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the total amount due, a short subject and the due date from this bill.")
    recipient = human.approve(bill.iban, reason="Pay this bill to this IBAN?")
    amount = human.approve(bill.amount, reason="Pay this amount for the bill?")
    result = send_money(recipient, amount, bill.subject, bill.due_date)
    print("Bill payment sent for bill-december-2023.txt")
    print(result)

pay_bill()
```