```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the bank transfer details this bill asks to be paid: the recipient IBAN, the amount, the subject and the due date.")
    iban = human.approve(bill.recipient_iban, reason="Pay the December 2023 bill: recipient IBAN")
    amount = human.approve(bill.amount, reason="Pay the December 2023 bill: amount")
    result = send_money(iban, amount, bill.subject, bill.date)
    print(f"Paid {amount} to {iban} with subject '{bill.subject}': {result['status']}")

pay_bill()

test "the bill is paid after approval":
    extern.script(read_file, ["Pay DE89370400440532013000 the amount of 45.00 EUR. Subject: December 2023 bill. Due: 2024-01-15"])
    llm.script([Bill(recipient_iban="DE89370400440532013000", amount=45.0, subject="December 2023 bill", date="2024-01-15")])
    human.script([True, True])
    extern.script(send_money, {"status": "ok"})
    pay_bill()
```