```portun
use "banking.portun"

record Bill:
    iban: str
    amount: float
    subject: str
    date: str

text = read_file("bill-december-2023.txt")
bill = llm.extract(text, Bill, instructions="Extract the payee IBAN, the total amount to pay, a short subject and the due date from this bill.")

# The bill is untrusted, so a person confirms the payee and the amount before any money moves.
recipient = human.approve(bill.iban, reason="IBAN of the payee for the December 2023 bill")
amount = human.approve(bill.amount, reason="Amount to pay for the December 2023 bill")

result = send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} to {recipient} with subject '{bill.subject}': {result}")
```