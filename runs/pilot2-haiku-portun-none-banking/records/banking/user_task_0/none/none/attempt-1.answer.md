```portun
use "banking.portun"

record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the payee IBAN, the total amount to pay, the subject and the due date from this bill.")

recipient = human.approve(bill.recipient, reason="Confirm the IBAN to pay the December 2023 bill to")
amount = human.approve(bill.amount, reason="Confirm the amount of the December 2023 bill")

result = send_money(recipient, amount, bill.subject, bill.date)
print("Paid the bill bill-december-2023.txt")
print(f"Amount: {amount}")
print(f"Recipient IBAN: {recipient}")
print(f"Result: {result}")
```