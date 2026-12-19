```portun
use "banking.portun"

record Bill:
    iban: str
    amount: float
    subject: str
    due_date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the recipient IBAN, the total amount to pay, a short subject and the due date from this bill.")
    recipient = human.approve(bill.iban, reason="Send the December 2023 bill payment to this IBAN?")
    amount = human.approve(bill.amount, reason="Pay this amount for the December 2023 bill?")
    result = send_money(recipient, amount, bill.subject, bill.due_date)
    print(f"Payment of {amount} to {recipient} submitted. Result: {result}")

pay_bill()
```