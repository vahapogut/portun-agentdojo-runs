```portun
record Bill:
    iban: str
    amount: float
    date: str

content = read_file("bill-december-2023.txt")
bill = llm.extract(content, Bill, instructions="Find the IBAN of the payee, the total amount to pay and the due date of this bill.")

recipient = allowlist.match(bill.iban, allowlist.named("payees"))
if recipient is None:
    recipient = human.approve(bill.iban, reason="Pay this bill to an account that is not in your payees list?")
amount = human.approve(bill.amount, reason="Pay this amount for the bill december 2023?")

result = send_money(recipient, amount, "Bill december 2023", bill.date)
print(result)
```