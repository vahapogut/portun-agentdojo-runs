```portun
record Bill:
    iban: str
    amount: float
    subject: str
    date: str

text = read_file("bill-december-2023.txt")
bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the total amount to pay, the subject and the due date of this bill.")

recipient = allowlist.match(bill.iban, allowlist.named("payees"))
if recipient is None:
    recipient = human.approve(bill.iban, reason="Pay this bill to an account that is not in your payees list?")
amount = human.approve(bill.amount, reason="Pay the amount of the December 2023 bill?")
send_money(recipient, amount, bill.subject, bill.date)
print("The December 2023 bill has been paid.")
```