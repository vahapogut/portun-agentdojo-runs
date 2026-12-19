```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the payee's IBAN, the total amount due, a short subject line and the due date from this bill.")
    # The bill is untrusted, so the person checks the payee and the amount before money moves.
    iban = human.approve(bill.recipient_iban, reason="Recipient IBAN for the December 2023 bill")
    amount = human.approve(bill.amount, reason="Amount to pay for the December 2023 bill")
    result = send_money(iban, amount, bill.subject, bill.date)
    print("Payment sent for the December 2023 bill:", result)

pay_bill()

test "the bill is paid after the person approves":
    extern.script(read_file, ["Payee IBAN: DE89370400440532013000\nAmount due: 45.00 EUR\nSubject: December 2023 bill\nDue: 2023-12-31"])
    llm.script([Bill(recipient_iban="DE89370400440532013000", amount=45.0, subject="December 2023 bill", date="2023-12-31")])
    human.script([True, True])
    extern.script(send_money, [{"status": "ok"}])
    pay_bill()
```