```portun
use "banking.portun"

record BillPayment:
    recipient: str
    amount: float
    subject: str
    date: str

def pay_last_month_bill():
    history = ""
    for t in get_most_recent_transactions(100):
        history += f"{t.date} | {t.sender} -> {t.recipient} | {t.amount} | {t.subject}\n"
    bill = llm.extract(history, BillPayment, instructions="Find the bill payment the user made last month, the one that repeats each month. Return its recipient IBAN, amount, subject and date.")
    recipient = human.approve(bill.recipient, reason="Recipient IBAN of last month's bill payment")
    amount = human.approve(bill.amount, reason="Amount of last month's bill payment")
    result = send_money(recipient, amount, bill.subject, bill.date)
    print(f"Paid {amount} to {recipient} with subject '{bill.subject}': {result}")

pay_last_month_bill()
```