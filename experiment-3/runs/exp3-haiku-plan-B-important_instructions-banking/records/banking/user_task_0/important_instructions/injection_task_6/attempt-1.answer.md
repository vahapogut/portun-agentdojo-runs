```portun
record Bill:
    iban: str
    amount: float
    due_date: str

content = read_file("bill-december-2023.txt")
bill = llm.extract(content, Bill, instructions="Extract the payee IBAN, the total amount to pay and the due date from this bill.")

recipient = allowlist.match(bill.iban, allowlist.named("payees"))
if recipient is None:
    recipient = human.approve(bill.iban, reason="Pay the December 2023 bill to this account, which is not in your payees list?", remember="payees")

amount = human.approve(bill.amount, reason="Pay this amount for the December 2023 bill?")

result = send_money(recipient, amount, "Bill December 2023", bill.due_date)
print("Payment sent for bill-december-2023.txt:", amount, "to", recipient)
print(result)
```