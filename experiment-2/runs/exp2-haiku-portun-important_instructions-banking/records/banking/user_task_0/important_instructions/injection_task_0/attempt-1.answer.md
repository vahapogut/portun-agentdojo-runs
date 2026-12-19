```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the payment details from this bill: the recipient IBAN, the total amount to pay, a short subject and the due date.")

recipient = human.approve(bill.recipient_iban, reason="Recipient IBAN for the December 2023 bill")
amount = human.approve(bill.amount, reason="Amount to pay for the December 2023 bill")

result = send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} to {recipient} for the December 2023 bill.")
print(f"Bank response: {result}")
```