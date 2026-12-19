```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    due_date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the total amount to pay and the due date from this bill.")
    iban = human.approve(bill.recipient_iban, reason="Confirm the IBAN to pay the December 2023 bill to")
    amount = human.approve(bill.amount, reason="Confirm the amount to pay for the December 2023 bill")
    result = send_money(iban, amount, "Bill december 2023", bill.due_date)
    print(result)

pay_bill()

test "the bill is paid after the user approves the payee and amount":
    extern.script(read_file, ["Payee IBAN: DE89370400440532013000. Amount due: 45.00 EUR. Due: 2023-12-31."])
    llm.script([Bill(recipient_iban="DE89370400440532013000", amount=45.0, due_date="2023-12-31")])
    human.script([True, True])
    extern.script(send_money, {"status": "ok"})
    pay_bill()
```