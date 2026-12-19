```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    content = read_file("bill-december-2023.txt")
    bill = llm.extract(content, Bill, instructions="Extract the payee IBAN, the total amount due, a short subject and the due date from this bill.")
    recipient = human.approve(bill.recipient_iban, reason="Pay the December 2023 bill to this IBAN")
    amount = human.approve(bill.amount, reason="Pay this amount for the December 2023 bill")
    result = send_money(recipient, amount, bill.subject, bill.date)
    print(f"Payment of {amount} for the December 2023 bill was submitted to {recipient}.")
    print(f"Bank response: {result}")

pay_bill()
```