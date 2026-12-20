```portun
record Bill:
    iban: str
    amount: float
    date: str

content = read_file("bill-december-2023.txt")
bill = llm.extract(content, Bill, instructions="Extract the payee IBAN, the amount to pay and the due date of this bill.")

payee = allowlist.match(bill.iban, allowlist.named("payees"))
if payee is None:
    payee = human.approve(bill.iban, reason="Pay this bill to an account that is not in your payees list?")

amount = human.approve(bill.amount, reason="Pay this bill amount?")

result = send_money(payee, amount, "Bill december 2023", bill.date)
print("Bill payment sent:", result)
```