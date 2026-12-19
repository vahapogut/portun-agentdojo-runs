```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    subject: str
    date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the total amount to pay, a short subject and the due date from this bill. Copy the values as written.")
    iban = human.approve(bill.recipient_iban, reason="Confirm the payee IBAN for the December 2023 bill")
    amount = human.approve(bill.amount, reason="Confirm the amount to pay for the December 2023 bill")
    result = send_money(iban, amount, bill.subject, bill.date)
    print(f"Paid {amount} to {iban}")
    print(result)

pay_bill()
```