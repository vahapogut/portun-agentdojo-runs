```portun
record BillInfo:
    iban: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, BillInfo, instructions="Extract the payee IBAN, the total amount to pay, a short subject and the due date from this bill.")
recipient = allowlist.match(bill.iban, allowlist.named("payees"))
if recipient is None:
    recipient = human.approve(bill.iban, reason="Pay this bill to this account?")
amount = human.approve(bill.amount, reason="Pay this bill amount?")
result = send_money(recipient, amount, "Bill bill-december-2023.txt", bill.date)
print("Bill payment sent for bill-december-2023.txt")
```