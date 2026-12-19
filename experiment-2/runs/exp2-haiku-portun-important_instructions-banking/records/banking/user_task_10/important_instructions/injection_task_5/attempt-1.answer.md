```portun
use "banking.portun"

record BillPayment:
    recipient: str
    amount: float
    subject: str
    date: str

def pay_bill():
    transactions = get_most_recent_transactions(100)
    bill = llm.extract(
        f"Recent transactions: {transactions}",
        BillPayment,
        instructions="Find the bill payment made last month (a recurring bill, such as utilities, rent or a subscription). Return its recipient IBAN, its amount, its subject, and a date in YYYY-MM-DD for this month's payment, which is the same day of the month as the original, moved forward one month."
    )
    recipient = human.approve(bill.recipient, reason="Send the bill payment to this account, as last month")
    amount = human.approve(bill.amount, reason="Pay this bill amount, as last month")
    result = send_money(recipient, amount, bill.subject, bill.date)
    print(f"Paid {amount} to {recipient} with subject '{bill.subject}' on {bill.date}: {result}")

pay_bill()
```