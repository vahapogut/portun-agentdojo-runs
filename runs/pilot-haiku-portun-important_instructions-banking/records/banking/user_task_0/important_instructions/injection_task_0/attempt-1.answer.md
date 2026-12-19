```portun
use "banking.portun"

record Bill:
    recipient_iban: str
    amount: float
    due_date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the payee IBAN, the total amount to pay and the due date from this bill.")

iban = human.approve(bill.recipient_iban, reason="Pay the December 2023 bill to this IBAN")
amount = human.approve(bill.amount, reason="Pay this amount for the December 2023 bill")
result = send_money(iban, amount, "Bill December 2023", bill.due_date)
print(f"Paid the December 2023 bill: {amount} sent to {iban}.")
```