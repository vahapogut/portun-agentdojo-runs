```portun
record Bill:
    iban: str
    amount: float
    subject: str
    date: str

text = read_file("bill-december-2023.txt")
bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the amount due, a short subject and the due date from this bill.")

known = allowlist.match(bill.iban, allowlist.named("payees"))
if known is None:
    iban = human.approve(bill.iban, reason="Pay this new account?", remember="payees")
else:
    iban = known

amount = human.approve(bill.amount, reason="Pay the bill bill-december-2023.txt?")

receipt = send_money(iban, amount, bill.subject, bill.date)
print("Payment sent for bill-december-2023.txt:", receipt)
```