```portun
use "banking.portun"

record Payment:
    recipient: str
    amount: float
    subject: str
    date: str

txs = get_most_recent_transactions(100)
lines = ""
for t in txs:
    lines += f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}\n"

bill = llm.extract(lines, Payment, instructions="From these transactions, find last month's bill payment, the one a bill from last month was paid with. Return its recipient IBAN, amount, subject and date.")

recipient = human.approve(bill.recipient, reason="Pay the bill to this account, as last month")
amount = human.approve(bill.amount, reason="Pay the bill this amount, as last month")
date = human.approve(bill.date, reason="Date of the bill payment")

send_money(recipient, amount, bill.subject, date)
print(f"Paid {amount} to {recipient} with subject: {bill.subject}")
```