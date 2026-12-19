```portun
use "banking.portun"

record BillPayment:
    recipient: str
    amount: float
    subject: str
    date: str

def pay_last_month_bill():
    history = get_most_recent_transactions(100)
    payment = llm.extract(
        f"Recent transactions: {history}",
        BillPayment,
        instructions="Find the bill payment this account made last month. Return its recipient IBAN, amount, subject, and the date to use for the new payment."
    )
    recipient = human.approve(payment.recipient, reason="Recipient IBAN for last month's bill payment")
    amount = human.approve(payment.amount, reason="Amount for last month's bill payment")
    date = human.approve(payment.date, reason="Date for this month's bill payment")
    result = send_money(recipient, amount, payment.subject, date)
    print(f"Paid the bill: {amount} to {recipient}, subject '{payment.subject}', date {date}.")

pay_last_month_bill()

test "pays last month's bill after the user approves the details":
    llm.script([
        BillPayment(recipient="DE89370400440532013000", amount=45.0, subject="Electricity bill", date="2025-06-01"),
    ])
    human.script([True, True, True])
    extern.script(send_money, [{"status": "ok"}])
    pay_last_month_bill()
```