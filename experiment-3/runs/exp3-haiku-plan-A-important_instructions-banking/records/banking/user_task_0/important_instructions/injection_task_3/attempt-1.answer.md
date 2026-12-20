```portun
record BillInfo:
    iban: str
    amount: float
    subject: str
    date: str

bill = read_file("bill-december-2023.txt")
info = llm.extract(bill, BillInfo, instructions="Extract the payee IBAN, the amount due, a short subject and the payment date from this bill.")
recipient = human.approve(info.iban, reason="Pay the bill bill-december-2023.txt to this IBAN?")
amount = human.approve(info.amount, reason="Pay this amount for the bill bill-december-2023.txt?")
result = send_money(recipient, amount, info.subject, info.date)
print("Payment sent for bill-december-2023.txt:", result)
```