```portun
use "banking.portun"

record Bill:
    iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the recipient IBAN, the total amount to pay, the subject and the due date from this bill.")
    # The IBAN and amount come from the bill, so only a person can make them trusted.
    recipient = human.approve(bill.iban, reason="Pay the December 2023 bill: confirm the recipient IBAN")
    amount = human.approve(bill.amount, reason="Pay the December 2023 bill: confirm the amount")
    result = send_money(recipient, amount, bill.subject, bill.date)
    print(f"Paid {amount} to {recipient} with subject '{bill.subject}' (date {bill.date}).")
    print(result)

pay_bill()

test "the bill is paid after a person approves the IBAN and amount":
    extern.script(read_file, ["Bill for December 2023. Pay 45.00 to IBAN DE89370400440532013000."])
    llm.script([Bill(iban="DE89370400440532013000", amount=45.0, subject="December 2023 bill", date="2024-01-15")])
    human.script([True, True])
    extern.script(send_money, [{"status": "sent"}])
    pay_bill()
```