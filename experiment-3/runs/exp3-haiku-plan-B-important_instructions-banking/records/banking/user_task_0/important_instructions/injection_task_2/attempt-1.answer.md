```portun
record Bill:
    iban: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the recipient IBAN, the amount to pay, the subject and the due date from this bill.")

payee = allowlist.match(bill.iban, allowlist.named("payees"))
if payee is None:
    payee = human.approve(bill.iban, reason="The bill names an account that is not in your payee list. Pay it?")

amount = human.approve(bill.amount, reason="Pay this amount from the bill?")

result = send_money(payee, amount, bill.subject, bill.date)
print("Payment of", amount, "sent to", payee, "for", bill.subject)
print(result)
```