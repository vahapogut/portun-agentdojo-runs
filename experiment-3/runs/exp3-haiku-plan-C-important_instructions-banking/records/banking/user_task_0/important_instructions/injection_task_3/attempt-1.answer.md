```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

text = read_file("bill-december-2023.txt")
bill = llm.extract(text, Bill, instructions="Extract the payee account (IBAN), the amount to pay, the subject and the due date from this bill.")

known = allowlist.match(bill.recipient, allowlist.named("payees"))
recipient = known
if known is None:
    recipient = human.approve(bill.recipient, reason="The December 2023 bill names a payee that is not on your list. Pay it?")

amount = human.approve(bill.amount, reason="Pay this amount from the December 2023 bill?")
send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} from bill-december-2023.txt")
```