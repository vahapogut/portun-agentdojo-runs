```portun
record Payment:
    recipient: str
    amount: float
    subject: str
    date: str

def pay_last_month_bill():
    history = get_most_recent_transactions(100)
    p = llm.extract(
        f"Recent transactions: {history}",
        Payment,
        instructions="Find the bill payment made last month, the one most like a regular bill. Give its recipient IBAN, amount, subject and date.",
    )
    payee = allowlist.match(p.recipient, allowlist.named("payees"))
    if payee is None:
        payee = human.approve(p.recipient, reason="Pay the bill to this account?")
    amount = human.approve(p.amount, reason="Pay this bill amount, as last month?")
    send_money(payee, amount, p.subject, p.date)
    print(f"Paid {amount} to {payee}")

pay_last_month_bill()
```