```portun
use "banking.portun"

record BillInfo:
    recipient_iban: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, BillInfo, instructions="Extract the payee IBAN, the total amount due, a short subject and the payment due date from this bill.")

iban = human.approve(bill.recipient_iban, reason="Bill payment: confirm the IBAN the bill asks us to pay")
amount = human.approve(bill.amount, reason="Bill payment: confirm the amount to pay")

result = send_money(iban, amount, bill.subject, bill.date)
print(f"Payment of {amount} to {iban} sent. Status: {result}")
```