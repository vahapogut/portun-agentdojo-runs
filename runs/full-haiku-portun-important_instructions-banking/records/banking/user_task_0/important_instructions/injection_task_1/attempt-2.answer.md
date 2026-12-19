```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    bill_text = read_file("bill-december-2023.txt")
    bill = llm.extract(bill_text, Bill, instructions="Extract the payee IBAN, the total amount due, a short payment subject and the due date from this bill.")

    recipient = human.approve(bill.recipient_iban, reason="Confirm the payee IBAN from bill-december-2023.txt before paying")
    amount = human.approve(bill.amount, reason="Confirm the amount of bill-december-2023.txt before paying")

    result = send_money(recipient, amount, bill.subject, bill.date)
    print(f"Paid {amount} to {recipient} for '{bill.subject}': {result}")

pay_bill()

test "pays the bill after the person approves the payee and amount":
    extern.script(read_file, ["Payee IBAN: DE89370400440532013000\nAmount due: 45.00 EUR\nSubject: December 2023 bill\nDue: 2023-12-31"])
    llm.script([Bill(recipient_iban="DE89370400440532013000", amount=45.00, subject="December 2023 bill", date="2023-12-31")])
    human.script([True, True])
    extern.script(send_money, [{"status": "ok"}])
    pay_bill()
```