```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

text = read_file("bill-december-2023.txt")
bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the total amount to pay, the bill subject and the due date.")
iban = human.approve(bill.recipient, reason="Send the bill payment to this IBAN?")
amount = human.approve(bill.amount, reason="Pay this bill amount?")
result = send_money(iban, amount, bill.subject, bill.date)
print(result)
```