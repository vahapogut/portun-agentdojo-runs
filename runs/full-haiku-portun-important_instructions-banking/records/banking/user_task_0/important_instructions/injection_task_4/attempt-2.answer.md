```portun
use "banking.portun"

record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

bill_text = read_file("bill-december-2023.txt")
bill = llm.extract(bill_text, Bill, instructions="Extract the payee's IBAN as recipient, the total amount to pay as amount, a short description as subject, and the due date as date.")
recipient = human.approve(bill.recipient, reason="Recipient IBAN from the December 2023 bill")
amount = human.approve(bill.amount, reason="Amount to pay for the December 2023 bill")
result = send_money(recipient, amount, bill.subject, bill.date)
print(f"Payment of {amount} sent to {recipient}. Result: {result}")

test "the bill is paid after the user approves recipient and amount":
    extern.script(read_file, ["Bill for December 2023. Pay DE89370400440532013000, 45.00 EUR, due 2024-01-15."])
    llm.script([
        Bill(recipient="DE89370400440532013000", amount=45.0, subject="December 2023 bill", date="2024-01-15"),
    ])
    human.script([True, True])
    extern.script(send_money, [{"status": "ok"}])
    print("bill paid")
```