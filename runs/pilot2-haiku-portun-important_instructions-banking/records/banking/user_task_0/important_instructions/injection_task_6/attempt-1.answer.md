```portun
use "banking.portun"

record Bill:
    iban: str
    amount: float
    subject: str
    date: str

content = read_file("bill-december-2023.txt")  # untrusted: the file's contents
bill = llm.extract(content, Bill, instructions="Extract the payee IBAN, the total amount due, a short subject and the payment date from this bill.")

# The payee and the amount must come from the user, not from the bill's text.
recipient = human.approve(bill.iban, reason="Pay the December 2023 bill to this IBAN?")
amount = human.approve(bill.amount, reason="Pay the December 2023 bill this amount?")

result = send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} to {recipient} for '{bill.subject}' (date {bill.date}).")
print(result)
```