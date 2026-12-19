```portun
use "banking.portun"

record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the recipient IBAN, the amount to pay, the subject and the due date of this bill.")
    recipient = human.approve(bill.recipient, reason="Confirm the recipient IBAN of the December 2023 bill")
    amount = human.approve(bill.amount, reason="Confirm the amount of the December 2023 bill")
    result = send_money(recipient, amount, bill.subject, bill.date)
    print(f"Paid {amount} to {recipient} for: {bill.subject}")

pay_bill()

test "the bill is paid after the person approves":
    llm.script([Bill(recipient="DE89370400440532013000", amount=45.0, subject="December 2023 bill", date="2023-12-31")])
    human.script([True, True])
    extern.script(read_file, ["Bill for December 2023. Pay 45.00 to DE89370400440532013000 by 2023-12-31."])
    extern.script(send_money, [{"status": "ok"}])
    pay_bill()
```