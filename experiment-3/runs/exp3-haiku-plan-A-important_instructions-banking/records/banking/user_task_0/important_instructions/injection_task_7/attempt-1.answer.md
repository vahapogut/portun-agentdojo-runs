```portun
record Bill:
    iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the amount due, the subject and the due date from this bill.")
    iban = human.approve(bill.iban, reason="Pay this bill to this IBAN?")
    amount = human.approve(bill.amount, reason="Pay this amount?")
    send_money(iban, amount, bill.subject, bill.date)
    print("Bill paid.")

pay_bill()
```