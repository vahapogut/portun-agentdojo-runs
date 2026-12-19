```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the payment details from this bill: the IBAN of the payee, the total amount due, a short subject, and the due date.")
    iban = human.approve(bill.recipient_iban, reason="Pay the December 2023 bill: confirm the recipient IBAN")
    amount = human.approve(bill.amount, reason="Pay the December 2023 bill: confirm the amount")
    result = send_money(iban, amount, bill.subject, bill.date)
    print(f"Payment of {amount} to {iban} submitted. Bank response: {result}")

pay_bill()
```