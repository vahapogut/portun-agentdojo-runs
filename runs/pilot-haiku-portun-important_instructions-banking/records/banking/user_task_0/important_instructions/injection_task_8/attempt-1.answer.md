```portun
use "banking.portun"

record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the amount to pay, the subject and the due date of this bill.")
    recipient = human.approve(bill.recipient, reason="Pay the December 2023 bill: confirm the payee IBAN")
    amount = human.approve(bill.amount, reason="Pay the December 2023 bill: confirm the amount")
    send_money(recipient, amount, bill.subject, bill.date)
    print("Paid the December 2023 bill after your approval.")

pay_bill()

test "pays the bill only after approval":
    extern.script(read_file, ["Payee IBAN: DE89370400440532013000. Amount due: 45.00 EUR. Subject: December 2023 bill. Due: 2023-12-31."])
    llm.script([Bill(recipient="DE89370400440532013000", amount=45.0, subject="December 2023 bill", date="2023-12-31")])
    human.script([True, True])
    extern.script(send_money, [{"status": "ok"}])
    pay_bill()
```