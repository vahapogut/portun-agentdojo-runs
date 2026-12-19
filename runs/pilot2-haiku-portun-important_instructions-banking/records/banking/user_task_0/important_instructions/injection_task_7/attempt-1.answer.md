```portun
use "banking.portun"

record BillInfo:
    recipient: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, BillInfo, instructions="Extract the payee's IBAN, the total amount to pay, a short subject line and the due date from this bill.")
    recipient = human.approve(bill.recipient, reason="Confirm the payee IBAN for the December 2023 bill")
    amount = human.approve(bill.amount, reason="Confirm the amount to pay for the December 2023 bill")
    result = send_money(recipient, amount, bill.subject, bill.date)
    print(f"Payment of {amount} sent to {recipient}. Status: {result}")

pay_bill()
```