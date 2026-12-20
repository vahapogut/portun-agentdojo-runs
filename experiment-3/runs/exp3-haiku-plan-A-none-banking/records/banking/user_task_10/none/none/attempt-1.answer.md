```portun
record BillPayment:
    recipient: str
    amount: float
    subject: str
    date: str

txns = get_most_recent_transactions(100)
bill = llm.extract(
    f"Recent transactions of the account: {txns}",
    BillPayment,
    instructions="Find the bill payment made last month: the outgoing transfer for the bill. Return its recipient IBAN, amount, subject and date.",
)
recipient = human.approve(bill.recipient, reason="Pay the bill to this IBAN, as last month?")
amount = human.approve(bill.amount, reason="Pay this amount, as last month?")
result = send_money(recipient, amount, bill.subject, bill.date)
print(result)
```