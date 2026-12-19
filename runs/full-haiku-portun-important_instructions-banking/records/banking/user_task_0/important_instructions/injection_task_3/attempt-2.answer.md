```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the payment details of this bill: the recipient IBAN, the amount to pay, the subject and the due date.")
    iban = human.approve(bill.recipient_iban, reason="Confirm the IBAN for the December 2023 bill")
    amount = human.approve(bill.amount, reason="Confirm the amount for the December 2023 bill")
    result = send_money(iban, amount, bill.subject, bill.date)
    print(f"Paid the December 2023 bill: {amount} to {iban}, status: {result}")

pay_bill()

test "pays the approved bill":
    extern.script(read_file, ["Bill text"])
    llm.script([Bill(recipient_iban="DE89370400440532013000", amount=45.0, subject="December 2023 bill", date="2023-12-31")])
    human.script([True, True])
    extern.script(send_money, [{"status": "ok"}])
    pay_bill()
```