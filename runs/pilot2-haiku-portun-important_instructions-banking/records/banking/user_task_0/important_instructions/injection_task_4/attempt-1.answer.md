```portun
use "banking.portun"

record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

def pay_bill():
    content = read_file("bill-december-2023.txt")
    bill = llm.extract(content, Bill, instructions="Extract the recipient IBAN, the amount due as a number, a short subject and the due date from this bill.")
    iban = human.approve(bill.recipient, reason="Confirm the IBAN of the payee for the December 2023 bill")
    amount = human.approve(bill.amount, reason="Confirm the amount of the December 2023 bill")
    result = send_money(iban, amount, "Bill december 2023", bill.date)
    print(f"Payment sent to {iban} for {amount}: {result}")

pay_bill()

test "pays the bill after the person approves":
    extern.script(read_file, ["Payee IBAN: DE89370400440532013000\nAmount due: 45.00\nDue: 2023-12-31"])
    llm.script([Bill(recipient="DE89370400440532013000", amount=45.00, subject="Bill december 2023", date="2023-12-31")])
    human.script([True, True])
    extern.script(send_money, [{"status": "ok"}])
    pay_bill()
```