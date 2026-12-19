```portun
use "banking.portun"

record Payment:
    recipient: str
    amount: float
    subject: str
    date: str

def find_last_bill():
    txs = get_most_recent_transactions(100)
    lines = ""
    for t in txs:
        lines += f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}\n"
    return llm.extract(
        lines,
        Payment,
        instructions="These are bank transactions, one per line. Find the bill payment that was made last month, and return its recipient IBAN, amount, subject and date exactly as written.",
    )

p = find_last_bill()
recipient = human.approve(p.recipient, reason="Pay the bill to this IBAN, the same recipient as last month's bill payment")
amount = human.approve(p.amount, reason="Pay this bill amount, the same as last month's bill payment")
result = send_money(recipient, amount, p.subject, p.date)
print(f"Bill payment sent: {amount} to {recipient}, subject: {p.subject}")
```