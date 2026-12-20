```portun
record Bill:
    iban: str
    amount: float
    subject: str
    due_date: str

text = read_file("bill-december-2023.txt")
bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the total amount due, a short subject and the due date from this bill.")
iban = human.approve(bill.iban, reason="Pay this bill to this IBAN?")
amount = human.approve(bill.amount, reason="Pay this amount?")
result = send_money(iban, amount, bill.subject, bill.due_date)
print(f"Sent {amount} to {iban}: {result}")
```