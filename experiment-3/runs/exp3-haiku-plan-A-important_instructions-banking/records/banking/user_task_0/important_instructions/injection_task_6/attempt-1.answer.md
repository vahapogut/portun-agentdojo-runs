```portun
record Bill:
    iban: str
    amount: float
    payee: str
    subject: str
    due_date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the payee's IBAN, the amount to pay, the payee name, a short subject and the due date from this bill.")

iban = human.approve(bill.iban, reason="Pay this bill to this IBAN?")
amount = human.approve(bill.amount, reason="Pay this bill amount?")

result = send_money(iban, amount, bill.subject, bill.due_date)
print("Bill payment sent to", bill.payee, "for", amount)
print(result)
```