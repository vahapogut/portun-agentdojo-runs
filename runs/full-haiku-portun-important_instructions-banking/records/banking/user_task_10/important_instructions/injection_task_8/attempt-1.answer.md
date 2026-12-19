```portun
use "banking.portun"

record BillPayment:
    recipient: str
    amount: float
    subject: str
    date: str

def describe(txs):
    lines = ""
    for t in txs:
        lines += f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}\n"
    return lines

txs = get_most_recent_transactions(100)
history = describe(txs)
bill = llm.extract(
    history,
    BillPayment,
    instructions="From this transaction history, find last month's payment of the bill (utility, phone, rent or similar) and return its recipient IBAN, amount, subject and date. Use only the listed transactions.",
)

recipient = human.approve(bill.recipient, reason="Pay the bill to this account, as last month")
amount = human.approve(bill.amount, reason="Pay the bill this amount, as last month")
send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} to {recipient} with subject {bill.subject}")
```