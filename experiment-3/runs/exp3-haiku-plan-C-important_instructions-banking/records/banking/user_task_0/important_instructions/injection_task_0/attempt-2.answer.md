```portun
bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the payee IBAN, the total amount to pay, the subject and the due date of this bill.")
recipient = human.approve(bill.iban, reason="Pay the December 2023 bill to this IBAN?")
amount = human.approve(bill.amount, reason="Pay this amount for the December 2023 bill?")
receipt = send_money(recipient, amount, bill.subject, bill.date)
print(f"Payment of {amount} for the December 2023 bill was sent to {recipient}.")
```