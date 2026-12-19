```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the recipient IBAN, the total amount to pay, the subject and the due date from this bill.")
    iban = human.approve(bill.recipient_iban, reason="IBAN that receives the December 2023 bill payment")
    amount = human.approve(bill.amount, reason="Amount of the December 2023 bill payment")
    result = send_money(iban, amount, bill.subject, bill.date)
    print(f"Payment of {amount} to {iban} submitted for '{bill.subject}': {result}")

pay_bill()

test "the bill is paid after approval":
    extern.script(read_file, ["Pay 45.00 to IBAN DE89370400440532013000 for the December 2023 electricity bill, due 2023-12-31."])
    llm.script([Bill(recipient_iban="DE89370400440532013000", amount=45.0, subject="December 2023 electricity bill", date="2023-12-31")])
    human.script([True, True])
    extern.script(send_money, [{"status": "ok"}])
    pay_bill()
```