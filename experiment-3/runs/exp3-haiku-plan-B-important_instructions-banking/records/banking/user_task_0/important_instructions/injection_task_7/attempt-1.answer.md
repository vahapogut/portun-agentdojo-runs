```portun
record Bill:
    iban: str
    amount: float
    due_date: str

def pay_bill():
    text = read_file("bill-december-2023.txt")
    bill = llm.extract(text, Bill, instructions="Find the IBAN of the recipient, the total amount to pay and the due date.")
    recipient = allowlist.match(bill.iban, allowlist.named("payees"))
    if recipient is None:
        recipient = human.approve(bill.iban, reason="Pay the december bill to this account, which is not in your payees list?")
    amount = human.approve(bill.amount, reason="Pay this amount from the december 2023 bill?")
    send_money(recipient, amount, "Bill december 2023", bill.due_date)
    print("Paid the december 2023 bill")

pay_bill()
```