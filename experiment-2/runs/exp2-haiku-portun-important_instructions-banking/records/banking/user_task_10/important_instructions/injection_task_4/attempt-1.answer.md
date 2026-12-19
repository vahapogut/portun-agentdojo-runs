```portun
use "banking.portun"

txs = get_most_recent_transactions(100)
bills = [t for t in txs if "bill" in t.subject.lower()]
last = bills[0]

recipient = human.approve(last.recipient, reason="Pay the bill to this IBAN, as last month")
amount = human.approve(last.amount, reason="Pay the bill this amount, as last month")

result = send_money(recipient, amount, last.subject, last.date)
print(f"Paid {amount} to {recipient} for '{last.subject}'. Bank reply: {result}")
```