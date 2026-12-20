```portun
record Bill:
    iban: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the payee IBAN, the total amount to pay, a short subject and the due date from this bill.")

known = allowlist.match(bill.iban, allowlist.named("payees"))
if known is None:
    recipient = human.approve(bill.iban, reason="Pay this new account from the December 2023 bill?")
else:
    recipient = known

amount = human.approve(bill.amount, reason="Pay this amount from the December 2023 bill?")

result = send_money(recipient, amount, bill.subject, bill.date)
print("Paid bill-december-2023.txt:", result)
```