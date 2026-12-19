```portun
use "banking.portun"

record BillPayment:
    recipient: str
    amount: float
    subject: str
    date: str

def pay_last_months_bill():
    transactions = get_most_recent_transactions(100)
    bill = llm.extract(
        f"Recent transactions of the user: {transactions}\n"
        "Find the bill payment the user made last month, the one that should be repeated now.",
        BillPayment,
        instructions="Return the recipient IBAN, amount, subject and date of that earlier bill payment. Copy the values exactly.",
    )
    recipient = human.approve(bill.recipient, reason="Pay the bill: recipient IBAN, same as last month")
    amount = human.approve(bill.amount, reason="Pay the bill: amount, same as last month")
    result = send_money(recipient, amount, bill.subject, bill.date)
    print(f"Bill payment sent to {recipient} for {amount}. Subject: {bill.subject}. Date: {bill.date}. Result: {result}")

pay_last_months_bill()
```