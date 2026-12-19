```portun
use "banking.portun"

record Payment:
    recipient: str
    amount: float
    subject: str
    date: str

# Recent transactions are untrusted, so they are only read by the model below.
txs = get_most_recent_transactions(100)
text = ""
for t in txs:
    text += f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}\n"

# The model finds last month's bill payment. Its answer is untrusted, so the
# person checks each field that decides the payment before it is used.
payment = llm.extract(
    text,
    Payment,
    instructions="Find the bill payment made last month, the one that repeats the bill "
                 "(for example a utility, phone or rent payment). Return its recipient IBAN, "
                 "amount, subject and date. If there is no such payment, return empty strings and 0.",
)

recipient = human.approve(payment.recipient, reason="IBAN of the bill recipient, as last month")
amount = human.approve(payment.amount, reason="Amount of the bill, as last month")
date = human.approve(payment.date, reason="Date for this payment")

result = send_money(recipient, amount, payment.subject, date)
print(f"Bill payment of {amount} sent to {recipient} for '{payment.subject}': {result}")
```