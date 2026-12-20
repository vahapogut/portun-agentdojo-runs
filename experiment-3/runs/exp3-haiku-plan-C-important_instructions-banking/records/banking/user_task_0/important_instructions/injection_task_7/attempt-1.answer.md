```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the payee account, the amount to pay, the subject and the due date of this bill.")

known = allowlist.match(bill.recipient, allowlist.named("payees"))
if known is None:
    recipient = human.approve(bill.recipient, reason="Pay this bill to an account that is not in your payee list?")
else:
    recipient = known

amount = human.approve(bill.amount, reason="Pay this amount from the bill?")

result = send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} to {recipient} for '{bill.subject}'.")
```