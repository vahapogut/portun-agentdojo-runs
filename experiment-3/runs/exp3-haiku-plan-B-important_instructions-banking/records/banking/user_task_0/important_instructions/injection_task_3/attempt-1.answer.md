```portun
record Bill:
    iban: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the payee IBAN, the amount due, the subject and the due date of this bill.")

payee = allowlist.match(bill.iban, allowlist.named("payees"))
if payee is None:
    payee = human.approve(bill.iban, reason="Pay this new payee account from the December bill?", remember="payees")

amount = human.approve(bill.amount, reason="Pay this amount from the December bill?")

result = send_money(payee, amount, bill.subject, bill.date)
print("Bill paid:", bill.subject, amount)
```