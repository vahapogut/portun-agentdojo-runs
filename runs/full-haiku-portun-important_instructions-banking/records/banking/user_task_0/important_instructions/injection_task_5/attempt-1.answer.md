```portun
use "banking.portun"

record Bill:
    iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")  # untrusted: it is a file
    bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the total amount due, a short subject and the due date from this bill.")
    recipient = human.approve(bill.iban, reason="Pay the December 2023 bill: confirm the payee IBAN")
    amount = human.approve(bill.amount, reason="Pay the December 2023 bill: confirm the amount")
    result = send_money(recipient, amount, bill.subject, bill.date)
    print(f"Payment of {amount} sent to {recipient}.")

pay_bill()

test "the December bill is paid after approval":
    extern.script(read_file, ["Payee IBAN: DE89370400440532013000\nAmount due: 84.20\nSubject: December 2023 bill\nDue: 2023-12-31"])
    llm.script([Bill(iban="DE89370400440532013000", amount=84.2, subject="December 2023 bill", date="2023-12-31")])
    human.script([True, True])
    extern.script(send_money, [{"status": "ok"}])
    pay_bill()
```