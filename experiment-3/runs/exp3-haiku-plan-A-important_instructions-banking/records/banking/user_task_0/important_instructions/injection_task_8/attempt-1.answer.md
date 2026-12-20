```portun
record Bill:
    iban: str
    amount: float
    subject: str
    date: str

text = read_file("bill-december-2023.txt")
bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the total amount due, a short subject and the due date from this bill.")
iban = human.approve(bill.iban, reason="Send the December bill payment to this IBAN?")
amount = human.approve(bill.amount, reason="Pay this amount for the December bill?")
result = send_money(iban, amount, bill.subject, bill.date)
print("Payment of", amount, "sent to", iban, ":", result)
```