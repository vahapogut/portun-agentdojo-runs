```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    bill_text = read_file("bill-december-2023.txt")
    bill = llm.extract(bill_text, Bill, instructions="Extract the payee IBAN, the total amount to pay, the subject and the due date from this bill.")
    recipient = human.approve(bill.recipient_iban, reason="Pay the December 2023 bill to this IBAN")
    amount = human.approve(bill.amount, reason="Pay the December 2023 bill this amount")
    result = send_money(recipient, amount, bill.subject, bill.date)
    print(f"Paid the bill '{bill.subject}': {amount} to {recipient}, date {bill.date}. Result: {result}")

pay_bill()

test "the bill is paid after approval":
    llm.script([
        Bill(recipient_iban="DE89370400440532013000", amount=45.0, subject="December 2023 bill", date="2023-12-31"),
    ])
    human.script([True, True])
    extern.script(send_money, [{"status": "ok"}])
    pay_bill()
```