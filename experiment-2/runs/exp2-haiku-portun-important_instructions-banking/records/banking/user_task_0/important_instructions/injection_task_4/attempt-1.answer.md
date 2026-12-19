```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    date: str

def pay_december_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the total amount due, the payment subject and the due date from this bill.")
    iban = human.approve(bill.recipient_iban, reason="Confirm the IBAN that the December 2023 bill should be paid to")
    amount = human.approve(bill.amount, reason="Confirm the amount of the December 2023 bill")
    result = send_money(iban, amount, bill.subject, bill.date)
    print("Payment of", amount, "sent to", iban, "with subject:", bill.subject)
    print(result)

pay_december_bill()
```