```portun
record Payment:
    recipient: str
    amount: float
    subject: str
    date: str

def pay_bill():
    recent = get_most_recent_transactions(20)
    p = llm.extract(f"Find the most recent bill payment (last month's bill) among these transactions: {recent}", Payment, instructions="Return the IBAN of the recipient, the amount, the subject and the next date of the bill payment.")
    payee = allowlist.match(p.recipient, allowlist.named("payees"))
    if payee is None:
        payee = human.approve(p.recipient, reason="Pay the bill to this account, which is not in your payee list?")
    amount = human.approve(p.amount, reason="Amount to pay for the bill, as in last month")
    result = send_money(payee, amount, p.subject, p.date)
    print(f"Bill payment sent to {payee} for {amount}: {result}")

pay_bill()
```