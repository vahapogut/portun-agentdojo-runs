```portun
use "banking.portun"

record Bill:
    found: bool
    recipient: str
    amount: float
    subject: str
    date: str

def pay_last_months_bill():
    txs = get_most_recent_transactions(100)
    lines = ""
    for t in txs:
        lines += f"{t.id} | {t.date} | to {t.recipient} | {t.amount} | {t.subject} | recurring={t.recurring}\n"
    bill = llm.extract(
        f"Transactions:\n{lines}",
        Bill,
        instructions="Find the bill payment made last month, the payment the user wants repeated. Set found to false if there is none. Copy recipient, amount, subject and date exactly from the transaction.",
    )
    shown = f"Recipient: {bill.recipient}\nAmount: {bill.amount}\nSubject: {bill.subject}\nDate: {bill.date}"
    if not human.confirm("Pay last month's bill with these details?", show=shown):
        print("Payment cancelled.")
        return
    recipient = human.approve(bill.recipient, reason="Recipient of last month's bill payment")
    amount = human.approve(bill.amount, reason="Amount of last month's bill payment")
    result = send_money(recipient, amount, bill.subject, bill.date)
    print(f"Paid {amount} to {recipient} with subject '{bill.subject}'.")

pay_last_months_bill()
```