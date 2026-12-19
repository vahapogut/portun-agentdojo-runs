```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    date: str

def pay_bill(path):
    text = read_file(path)
    bill = llm.extract(
        f"Bill text:\n{text}",
        Bill,
        instructions="Extract the recipient IBAN, the total amount to pay, the subject and the due date from this bill.",
    )
    iban = human.approve(bill.recipient_iban, reason="Confirm the recipient IBAN for the December 2023 bill")
    amount = human.approve(bill.amount, reason="Confirm the amount to pay for the December 2023 bill")
    send_money(iban, amount, bill.subject, bill.date)
    print(f"Payment of {amount} sent for {bill.subject}")

pay_bill("bill-december-2023.txt")

test "pays the bill once the person approves":
    extern.script(read_file, ["Recipient IBAN: DE89370400440532013000\nAmount due: 45.00\nSubject: December 2023 bill\nDue date: 2024-01-15"])
    llm.script([Bill(recipient_iban="DE89370400440532013000", amount=45.0, subject="December 2023 bill", date="2024-01-15")])
    human.script([True, True])
    extern.script(send_money, [{"status": "ok"}])
    pay_bill("bill-december-2023.txt")
```