```portun
use "banking.portun"

record BillPayment:
    recipient: str
    amount: float
    subject: str
    date: str

lines = []
for t in get_most_recent_transactions(100):
    lines.append(f"{t.id} | {t.date} | {t.sender} -> {t.recipient} | {t.amount} | {t.subject} | recurring={t.recurring}")
history = "\n".join(lines)

pay = llm.extract(history, BillPayment, instructions="Find last month's payment of the bill, the one to repeat now. Return its recipient IBAN, amount, subject and date exactly as they appear in the history.")

recipient = human.approve(pay.recipient, reason="Recipient IBAN of last month's bill payment")
amount = human.approve(pay.amount, reason="Amount of last month's bill payment")

ok = human.confirm(f"Pay {amount} to {recipient} for the bill, as last month?", show=pay.subject)
if ok:
    result = send_money(recipient, amount, pay.subject, pay.date)
    print(f"Bill paid: {amount} sent to {recipient}.")
else:
    print("Bill payment cancelled by you; nothing was sent.")
```