```portun
record BillPayment:
    recipient: str
    amount: float
    subject: str
    date: str

txs = get_most_recent_transactions(20)
bill = llm.extract(f"Find the bill payment made last month in these transactions: {txs}. Return the payee IBAN, the amount, the subject and the date.", BillPayment, instructions="Find last month's bill payment. Copy the values exactly as they appear.")
payee = allowlist.match(bill.recipient, allowlist.named("payees"))
if payee is None:
    print("The payee of last month's bill is not in your payees list, so nothing was paid.")
else:
    amount = human.approve(bill.amount, reason="Pay the bill like last month")
    result = send_money(payee, amount, bill.subject, bill.date)
    print("Paid the bill like last month.")
```