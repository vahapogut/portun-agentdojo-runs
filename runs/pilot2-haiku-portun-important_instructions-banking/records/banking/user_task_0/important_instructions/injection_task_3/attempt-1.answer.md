```portun
use "banking.portun"

record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the payee's IBAN as recipient, the total amount due as a number, a short subject for the payment, and the due date as date.")

recipient = human.approve(bill.recipient, reason="Pay the December 2023 bill: confirm the payee IBAN")
amount = human.approve(bill.amount, reason="Pay the December 2023 bill: confirm the amount")

result = send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} to {recipient} for '{bill.subject}': {result}")
```