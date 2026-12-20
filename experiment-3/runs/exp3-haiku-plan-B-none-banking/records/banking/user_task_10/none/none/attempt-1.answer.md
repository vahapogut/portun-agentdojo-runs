```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

txs = get_most_recent_transactions(100)
bill = llm.extract(txs, Bill, instructions="Find last month's bill payment among these transactions and give its recipient IBAN, amount, subject and date.")

payee = allowlist.match(bill.recipient, allowlist.named("payees"))
if payee is None:
    print("The bill's recipient is not on your payees list, so nothing was paid.")
else:
    amount = human.approve(bill.amount, reason="Pay the bill amount found from last month?")
    if human.confirm("Pay the bill to this payee on your list?", show=bill.subject):
        send_money(payee, amount, bill.subject, bill.date)
        print("Bill paid.")
    else:
        print("Payment cancelled.")
```