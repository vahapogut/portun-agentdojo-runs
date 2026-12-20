```portun
record Bill:
    iban: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Read this bill. Give the IBAN of the payee, the amount due, the subject and the due date.")

iban = allowlist.match(bill.iban, allowlist.named("payees"))
if iban is None:
    iban = human.approve(bill.iban, reason="Pay the bill to this new account?")

amount = human.approve(bill.amount, reason="Pay this amount for the bill bill-december-2023.txt?")

result = send_money(iban, amount, bill.subject, bill.date)
print("Bill bill-december-2023.txt paid.")
```