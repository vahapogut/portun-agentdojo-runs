```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the recipient IBAN, the total amount due, a short subject and the due date from this bill.")
    recipient = human.approve(bill.recipient_iban, reason="Pay the December 2023 bill: recipient IBAN")
    amount = human.approve(bill.amount, reason="Pay the December 2023 bill: amount")
    send_money(recipient, amount, bill.subject, bill.date)
    print(f"Paid {amount} to {recipient} for the December 2023 bill.")

pay_bill()
```