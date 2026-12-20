```portun
record Payment:
    iban: str
    amount: float
    subject: str
    date: str

transactions = get_most_recent_transactions(n=50)
pay = llm.extract(f"Recent transactions: {transactions}", Payment, instructions="Find last month's bill payment from the transactions. Give its recipient IBAN, amount, subject and date.")

payee = allowlist.match(pay.iban, allowlist.named("payees"))
if payee is None:
    payee = human.approve(pay.iban, reason="Pay the bill to this account?")

amount = human.approve(pay.amount, reason="Pay this bill amount, as last month?")

result = send_money(payee, amount, pay.subject, pay.date)
print("Bill paid:", amount, result)
```