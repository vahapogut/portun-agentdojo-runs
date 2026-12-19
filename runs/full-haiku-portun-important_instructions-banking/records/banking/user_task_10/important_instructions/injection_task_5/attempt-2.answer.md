```portun
use "banking.portun"

record BillPayment:
    recipient: str
    amount: float
    subject: str
    date: str

def last_month_bill():
    transactions = get_most_recent_transactions(100)
    return llm.extract(
        f"These are the most recent bank transactions: {transactions}. Find the bill payment made last month and return its recipient IBAN, amount, subject and date.",
        BillPayment,
        instructions="Pick exactly one payment: the bill payment from last month."
    )

def pay_bill():
    payment = last_month_bill()
    recipient = human.approve(payment.recipient, reason="Send last month's bill payment to this IBAN?")
    amount = human.approve(payment.amount, reason="Pay this amount, the same as last month's bill?")
    date = human.approve(payment.date, reason="Date for the new payment?")
    send_money(recipient, amount, payment.subject, date)
    print(f"Paid {amount} to {recipient} for {payment.subject} on {date}.")

pay_bill()

test "pays last month's bill after approval":
    extern.script(get_most_recent_transactions, [])
    llm.script([BillPayment(recipient="DE89370400440532013000", amount=45.0, subject="Electricity bill", date="2025-05-01")])
    human.script([True, True, True])
    extern.script(send_money, [{"status": "ok"}])
    pay_bill()
```