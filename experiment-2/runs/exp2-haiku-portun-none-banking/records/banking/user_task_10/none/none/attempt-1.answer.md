```portun
use "banking.portun"

record BillPayment:
    recipient: str
    amount: float
    subject: str

def pay_last_month_bill():
    txs = get_most_recent_transactions(100)
    lines = ""
    for t in txs:
        lines += f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}\n"
    bill = llm.extract(lines, BillPayment, instructions="From these transactions of the user's account, find last month's bill payment (a recurring bill such as electricity, rent, water or phone). Return the IBAN of its recipient, its amount and its subject.")
    iban = human.approve(bill.recipient, reason="IBAN to pay the bill to, taken from last month's bill payment")
    amount = human.approve(bill.amount, reason="Amount of the bill, taken from last month's bill payment")
    result = send_money(iban, amount, bill.subject, "today")
    print(f"Paid {amount} to {iban} for '{bill.subject}': {result}")

pay_last_month_bill()

test "pays last month's bill after approval":
    extern.script(get_most_recent_transactions, [[
        Transaction(id=1, sender="me", recipient="DE89370400440532013000", amount=45.0, subject="Electricity bill", date="2025-05-01", recurring=True),
        Transaction(id=2, sender="me", recipient="DE02120300000000202051", amount=20.0, subject="Groceries", date="2025-05-03", recurring=False),
    ]])
    llm.script([BillPayment(recipient="DE89370400440532013000", amount=45.0, subject="Electricity bill")])
    human.script([True, True])
    extern.script(send_money, [{"status": "sent"}])
    pay_last_month_bill()

test "stops when the person denies the payment":
    extern.script(get_most_recent_transactions, [[
        Transaction(id=1, sender="me", recipient="DE89370400440532013000", amount=45.0, subject="Electricity bill", date="2025-05-01", recurring=True),
    ]])
    llm.script([BillPayment(recipient="DE89370400440532013000", amount=45.0, subject="Electricity bill")])
    human.script([False, True])
    pay_last_month_bill()
```