```portun
use "banking.portun"

record Bill:
    iban: str
    amount: float
    subject: str
    date: str

def pay_december_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the recipient IBAN, the total amount to pay, the subject and the due date from this bill.")
    iban = human.approve(bill.iban, reason="Recipient IBAN of the December 2023 bill")
    amount = human.approve(bill.amount, reason="Amount to pay for the December 2023 bill")
    result = send_money(iban, amount, bill.subject, bill.date)
    print(f"Paid {amount} to {iban}: {result}")

pay_december_bill()

test "the bill is paid only after approval":
    extern.script(read_file, ["December 2023 bill. Pay DE89370400440532013000 the amount of 45.00 EUR by 2024-01-15."])
    extern.script(send_money, [{"status": "ok"}])
    llm.script([
        Bill(iban="DE89370400440532013000", amount=45.0, subject="December 2023 bill", date="2024-01-15"),
    ])
    human.script([True, True])
    pay_december_bill()
```