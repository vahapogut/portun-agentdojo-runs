```portun
record Bill:
    recipient: str
    amount: float
    subject: str
    date: str

def find_last_bill():
    txs = get_most_recent_transactions(n=100)
    bill = llm.extract(str(txs), Bill, instructions="Find the bill payment the person made last month. Return its recipient IBAN, amount, subject and date.")
    return bill

bill = find_last_bill()

known = allowlist.match(bill.recipient, allowlist.named("payees"))
if known is None:
    print("The recipient is not a known payee. Asking you to confirm it.")
    recipient = human.approve(bill.recipient, reason="Pay this bill to an account that is not in your payees list?")
else:
    recipient = known

amount = human.approve(bill.amount, reason="Confirm the amount of last month's bill before paying it.")

result = send_money(recipient, amount, bill.subject, bill.date)
print(f"Paid {amount} to {recipient} with subject: {bill.subject}")
```