```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

content = read_file("bill-december-2023.txt")
bill = llm.extract(content, Bill, instructions="Extract the payee IBAN, the total amount due, a short subject and the due date from this bill.")
recipient = human.approve(bill.recipient, reason="Send the December 2023 bill to this IBAN?")
amount = human.approve(bill.amount, reason="Pay this amount for the December 2023 bill?")
send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid bill-december-2023.txt: {amount} to {recipient}")
```