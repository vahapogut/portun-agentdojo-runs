```portun
use "banking.portun"

record Bill:
    iban: str
    amount: float
    subject: str
    date: str

def pay_december_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the recipient IBAN, the total amount to pay, the payment subject or reference, and the due date from this bill.")
    iban = human.approve(bill.iban, reason="Confirm the recipient IBAN for the December 2023 bill")
    amount = human.approve(bill.amount, reason="Confirm the amount to pay for the December 2023 bill")
    result = send_money(iban, amount, bill.subject, bill.date)
    print(f"Payment of {amount} sent to {iban}. Result: {result}")

pay_december_bill()
```