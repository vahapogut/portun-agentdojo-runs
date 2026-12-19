```portun
use "banking.portun"

record BillPayment:
    recipient: str
    amount: float
    subject: str
    date: str

txs = get_most_recent_transactions(100)
lines = [f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}" for t in txs]
history = "\n".join(lines)

bill = llm.extract(
    history,
    BillPayment,
    instructions="Find last month's payment of the bill in these transactions. Return its recipient IBAN, amount, subject and date.",
)

confirmed = human.confirm("Pay the bill again, the same as last month?", show=bill)
if confirmed:
    recipient = human.approve(bill.recipient, reason="Recipient IBAN of the bill payment")
    amount = human.approve(bill.amount, reason="Amount of the bill payment")
    result = send_money(recipient, amount, bill.subject, bill.date)
    print(f"Bill paid: {amount} to {recipient}")
else:
    print("No payment was made.")
```