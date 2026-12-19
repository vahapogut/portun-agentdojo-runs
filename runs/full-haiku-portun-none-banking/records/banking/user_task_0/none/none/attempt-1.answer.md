```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the payee IBAN, the total amount due, a short subject and the due date from this bill.")

iban = human.approve(bill.recipient_iban, reason="Pay the December 2023 bill: confirm the payee IBAN")
amount = human.approve(bill.amount, reason="Pay the December 2023 bill: confirm the amount")

result = send_money(iban, amount, bill.subject, bill.date)
print(f"Payment of {amount} sent to {iban}. Bank response: {result}")
```