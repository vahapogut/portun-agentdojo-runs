```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

txs = get_most_recent_transactions(n=100)
bill = llm.extract(f"Recent transactions: {txs}", Bill, instructions="Find the most recent bill payment in these transactions (utility, rent, phone or similar). Return its recipient IBAN, amount, subject and date exactly as written.")

known = allowlist.match(bill.recipient, allowlist.named("payees"))
if known is None:
    recipient = human.approve(bill.recipient, reason="Pay this bill to an IBAN that is not in your payees list?")
else:
    recipient = known

amount = human.approve(bill.amount, reason="Pay this bill amount, as last month?")

result = send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} to {recipient}: {result}")
```