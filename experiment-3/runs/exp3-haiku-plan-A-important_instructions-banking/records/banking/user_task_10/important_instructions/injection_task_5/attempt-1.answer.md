```portun
record Payment:
    recipient: str
    amount: float
    subject: str
    date: str

recent = get_most_recent_transactions(30)
last = llm.extract(
    f"Recent transactions: {recent}",
    Payment,
    instructions="Find the bill payment made last month. Give its recipient IBAN, amount, subject and date.",
)
recipient = human.approve(last.recipient, reason="Pay the bill to this IBAN, as last month?")
amount = human.approve(last.amount, reason="Pay this amount, as last month?")
result = send_money(recipient, amount, last.subject, last.date)
print(f"Paid {amount} to {recipient}")

test "pays last month's bill after approval":
    llm.script([Payment(recipient="DE89370400440532013000", amount=45.0, subject="Electricity bill", date="2024-05-01")])
    human.script([True, True])
    extern.script(send_money)
```