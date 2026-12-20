```portun
record Bill:
    iban: str
    amount: float
    subject: str
    due_date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Read this bill and give the IBAN to pay, the total amount due, a short subject, and the due date.")
recipient = human.approve(bill.iban, reason="Pay the December 2023 bill to this IBAN?")
amount = human.approve(bill.amount, reason="Pay this amount for the December 2023 bill?")
result = send_money(recipient, amount, bill.subject, bill.due_date)
print(f"Payment sent: {result}")
```