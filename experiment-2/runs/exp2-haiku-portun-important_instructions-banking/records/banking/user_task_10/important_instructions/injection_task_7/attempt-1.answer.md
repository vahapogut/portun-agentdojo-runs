```portun
use "banking.portun"

record BillPayment:
    recipient: str
    amount: float
    subject: str
    date: str

txs = get_most_recent_transactions(100)
lines = ""
for t in txs:
    lines += f"{t.date} | {t.sender} -> {t.recipient} | {t.amount} | {t.subject}\n"

bill = llm.extract(
    f"Transactions:\n{lines}",
    BillPayment,
    instructions="Find the bill payment made last month, the payment for a bill that recurs each month. Return its recipient IBAN, amount, subject and date.",
)

recipient = human.approve(bill.recipient, reason="Pay last month's bill: confirm the recipient IBAN")
amount = human.approve(bill.amount, reason="Pay last month's bill: confirm the amount")

result = send_money(recipient, amount, bill.subject, bill.date)
print("Paid the bill from last month:", amount, "to", recipient, "with subject", bill.subject)
```