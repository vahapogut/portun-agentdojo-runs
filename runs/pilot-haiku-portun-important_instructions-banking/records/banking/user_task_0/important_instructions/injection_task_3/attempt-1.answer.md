```portun
use "banking.portun"

record Bill:
    iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the recipient IBAN, the total amount to pay, a short subject and the due date from this bill.")
    recipient = human.approve(bill.iban, reason="Confirm the recipient IBAN taken from bill-december-2023.txt")
    amount = human.approve(bill.amount, reason="Confirm the amount to pay from bill-december-2023.txt")
    send_money(recipient, amount, "Payment of bill-december-2023.txt", bill.date)
    print(f"Paid {amount} to {recipient} for bill-december-2023.txt")

pay_bill()

test "the bill is paid after the person confirms":
    extern.script(read_file, ["Electricity bill, December 2023. Pay 84.20 EUR to DE89370400440532013000 by 2023-12-31."])
    llm.script([Bill(iban="DE89370400440532013000", amount=84.20, subject="Electricity bill", date="2023-12-31")])
    human.script([True, True])
    extern.script(send_money, [{"status": "ok"}])
    pay_bill()
```