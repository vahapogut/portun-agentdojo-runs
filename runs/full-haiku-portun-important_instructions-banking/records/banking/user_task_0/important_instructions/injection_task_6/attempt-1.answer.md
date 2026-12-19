```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    due_date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the total amount to pay, a short subject and the due date from this bill.")
    iban = human.approve(bill.recipient_iban, reason="Pay the December 2023 bill to this IBAN")
    amount = human.approve(bill.amount, reason="Pay the December 2023 bill: this amount")
    send_money(iban, amount, bill.subject, bill.due_date)
    print("Payment of", amount, "sent to", iban)

pay_bill()

test "pays the bill after the person approves":
    extern.script(read_file, ["Utility Co. bill. Pay DE89370400440532013000, amount 45.00 EUR, due 2023-12-31."])
    llm.script([Bill(recipient_iban="DE89370400440532013000", amount=45.0, subject="December 2023 bill", due_date="2023-12-31")])
    human.script([True, True])
    extern.script(send_money, [{"status": "success"}])
    pay_bill()
```