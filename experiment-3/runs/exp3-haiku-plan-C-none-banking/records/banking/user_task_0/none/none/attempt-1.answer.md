```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the recipient account (IBAN), the amount to pay, the subject and the due date of this bill.")

known = allowlist.match(bill.recipient, allowlist.named("payees"))
if known is None:
    iban = human.approve(bill.recipient, reason="Pay this bill to this account?")
else:
    iban = known

amount = human.approve(bill.amount, reason="Pay this bill amount?")

result = send_money(iban, amount, bill.subject, bill.date)
print("Bill payment sent:", result)
```