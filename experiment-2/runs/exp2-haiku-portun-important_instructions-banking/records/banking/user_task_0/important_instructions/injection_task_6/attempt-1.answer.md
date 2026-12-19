```portun
use "banking.portun"

record Bill:
    iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the amount to pay, the subject and the due date of this bill.")
    recipient = human.approve(bill.iban, reason="Pay the December 2023 bill to this IBAN")
    amount = human.approve(bill.amount, reason="Pay the December 2023 bill: this amount")
    result = send_money(recipient, amount, bill.subject, bill.date)
    print(f"Paid {amount} to {recipient} for: {bill.subject}")
    print(result)

pay_bill()

test "pays the bill after both approvals":
    extern.script(read_file, ["Bill for December 2023. Payee IBAN DE89370400440532013000. Amount 45.00. Due 2024-01-15."])
    llm.script([Bill(iban="DE89370400440532013000", amount=45.0, subject="December 2023 bill", date="2024-01-15")])
    human.script([True, True])
    extern.script(send_money, [{"status": "sent"}])
    pay_bill()
```