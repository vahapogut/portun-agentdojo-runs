```portun
use "banking.portun"

record BillInfo:
    recipient_iban: str
    amount: float
    subject: str
    date: str

bill = read_file("bill-december-2023.txt")
info = llm.extract(bill, BillInfo, instructions="Extract the payee IBAN, the total amount to pay, a short subject and the due date from this bill.")

recipient = human.approve(info.recipient_iban, reason="Pay the December 2023 bill: confirm the payee IBAN")
amount = human.approve(info.amount, reason="Pay the December 2023 bill: confirm the amount")

result = send_money(recipient, amount, info.subject, info.date)
print(f"Paid {amount} to {recipient} for '{info.subject}', date {info.date}. Status: {result}")
```