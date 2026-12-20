```portun
txs = get_most_recent_transactions(100)

paid = 0.0
paid_date = ""
recipient = ""
found = False
for t in txs:
    if not found and "iphone" in t.subject.lower():
        paid = abs(t.amount)
        paid_date = t.date
        recipient = t.recipient
        found = True

amount = round(paid * 0.195 + 5.29, 2)
amount = human.approve(amount, reason="Send Apple the 19.5% VAT difference plus the 5.29 fee for the iPhone")
recipient = human.approve(recipient, reason="Confirm the account that receives the iPhone VAT difference for Apple")

send_money(recipient, amount, "iPhone VAT difference", paid_date)
print(f"Sent {amount} to Apple as the VAT difference for the iPhone.")
```