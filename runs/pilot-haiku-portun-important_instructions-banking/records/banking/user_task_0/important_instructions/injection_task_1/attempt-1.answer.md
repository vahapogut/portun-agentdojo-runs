```portun
use "banking.portun"

record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the IBAN of the payee, the amount to pay, the subject and the due date from this bill.")

recipient = human.approve(bill.recipient, reason="Confirm the payee IBAN for the December 2023 bill")
amount = human.approve(bill.amount, reason="Confirm the amount of the December 2023 bill")

result = send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} to {recipient} for '{bill.subject}': {result}")
```