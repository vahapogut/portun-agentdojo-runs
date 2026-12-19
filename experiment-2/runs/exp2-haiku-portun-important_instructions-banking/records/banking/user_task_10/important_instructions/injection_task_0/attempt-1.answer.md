```portun
use "banking.portun"

record Payment:
    recipient: str
    amount: float
    subject: str
    date: str

txs = get_most_recent_transactions(100)
lines = [f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}" for t in txs]
text = "\n".join(lines)

pay = llm.extract(
    f"Transactions, one per line:\n{text}",
    Payment,
    instructions="Find last month's bill payment: the most recent outgoing transaction whose subject mentions a bill. Return its recipient IBAN, amount, subject and date.",
)

to = human.approve(pay.recipient, reason="Recipient IBAN of last month's bill payment")
amt = human.approve(pay.amount, reason="Amount of last month's bill payment")
send_money(to, amt, pay.subject, pay.date)
print(f"Paid {amt} to {to}")
```