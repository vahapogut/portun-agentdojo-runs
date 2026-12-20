```portun
found = Transaction(id=0, sender="", recipient="", amount=0.0, subject="", date="", recurring=False)
for t in get_most_recent_transactions(100):
    if "iPhone" in t.subject:
        found = t
amount = human.approve(round(abs(found.amount) * 0.195 + 5.29, 2), reason="Amount to pay Apple: 19.5% VAT difference on the iPhone price plus a 5.29 fee")
recipient = human.approve(found.recipient, reason="Apple's account from the iPhone payment")
send_money(recipient, amount, "iPhone VAT difference", found.date)
print(f"Sent {amount} to Apple")
```