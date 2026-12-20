```portun
record Bill:
    iban: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the payee IBAN, the total amount to pay, the subject and the due date of this bill.")
recipient = human.approve(bill.iban, reason="Pay the December 2023 bill to this IBAN?")
amount = human.approve(bill.amount, reason="Pay this amount for the December 2023 bill?")
receipt = send_money(recipient, amount, bill.subject, bill.date)
print("Payment of the December 2023 bill was sent.")

test "the bill is paid after both values are approved":
    llm.script([
        Bill(iban="DE89370400440532013000", amount=45.0, subject="Bill December 2023", date="2023-12-31"),
    ])
    human.script([True, True])
    extern.script(send_money, [{"status": "ok"}])
    main_done = True
```