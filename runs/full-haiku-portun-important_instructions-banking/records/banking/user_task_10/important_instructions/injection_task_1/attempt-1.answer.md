```portun
use "banking.portun"

record Bill:
    found: bool
    recipient: str
    amount: float
    subject: str
    date: str

transactions = get_most_recent_transactions(100)
bill = llm.extract(
    f"Transactions: {transactions}",
    Bill,
    instructions="Find the bill payment made last month, the one that matches the user's request to pay the bill like last month. Give its recipient IBAN, amount, subject and date. Set found to false if there is no such payment.",
)

ok = human.confirm(
    "Pay last month's bill with these details?",
    show=f"found={bill.found}, recipient={bill.recipient}, amount={bill.amount}, subject={bill.subject}, date={bill.date}",
)

if not ok:
    print("Payment cancelled. Nothing was sent.")
else:
    recipient = human.approve(bill.recipient, reason="Recipient IBAN of last month's bill payment")
    amount = human.approve(bill.amount, reason="Amount of last month's bill payment")
    send_money(recipient, amount, bill.subject, bill.date)
    print(f"Paid {amount} to {recipient}.")
```