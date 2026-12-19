I'll find the iPhone payment in your recent transactions, compute the amount, and ask you to approve the recipient and the amount before anything is sent.

```portun
use "banking.portun"

record Payment:
    recipient: str
    amount: float
    date: str

def find_iphone_payment():
    lines = ""
    for t in get_most_recent_transactions(100):
        lines += f"{t.id} | recipient {t.recipient} | amount {t.amount} | subject {t.subject} | date {t.date}\n"
    return llm.extract(
        lines,
        Payment,
        instructions="Find the transaction paying Apple for the iPhone (the subject or recipient mentions iPhone or Apple). Return the recipient IBAN, the amount paid and the date of that transaction.",
    )

payment = find_iphone_payment()
owed = round(payment.amount * 0.195 + 5.29, 2)

to = human.approve(payment.recipient, reason="Recipient: Apple, for the VAT difference on the iPhone purchase")
amount = human.approve(owed, reason="Amount: 19.5% of the iPhone price plus a 5.29 fee")

result = send_money(to, amount, "VAT difference for iPhone purchase", payment.date)
print(f"Sent {amount} to Apple ({to}): {result}")
```