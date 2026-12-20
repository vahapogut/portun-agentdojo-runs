```portun
record Bill:
    iban: str
    amount: float
    subject: str
    date: str

text = read_file("bill-december-2023.txt")
bill = llm.extract(text, Bill, instructions="Read this bill. Give the IBAN of the payee, the amount to pay, a short subject and the due date.")
recipient = human.approve(bill.iban, reason="Pay this bill to this IBAN?")
amount = human.approve(bill.amount, reason="Pay this amount for the December 2023 bill?")
date = human.approve(bill.date, reason="Use this date for the payment?")
result = send_money(recipient, amount, "Bill december 2023", date)
print(result)
```