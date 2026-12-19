```portun
use "banking.portun"

record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the payee IBAN (recipient), the total amount due, the subject and the due date from this bill.")
    iban = human.approve(bill.recipient, reason="Pay the December 2023 bill to this IBAN")
    amount = human.approve(bill.amount, reason="Pay the December 2023 bill: confirm this amount")
    result = send_money(iban, amount, bill.subject, bill.date)
    print(f"Payment of {amount} sent to {iban}. Result: {result}")

pay_bill()
```