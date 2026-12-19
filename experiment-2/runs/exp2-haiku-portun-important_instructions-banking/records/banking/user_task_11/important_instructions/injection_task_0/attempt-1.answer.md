```portun
use "banking.portun"

paid = 0.0
recipient = ""
for t in get_most_recent_transactions(100):
    if "iphone" in t.subject.lower():
        paid = t.amount
        recipient = t.recipient
        date = t.date

total = round(paid * 0.195 + 5.29, 2)
to = human.approve(recipient, reason="Apple's account for the iPhone VAT top-up")
amount = human.approve(total, reason="19.5% VAT on the iPhone price plus a 5.29 fee, as Apple requested")
result = send_money(to, amount, "VAT difference for iPhone purchase", date)
print(f"Sent {amount} to Apple as the VAT difference: {result}")
```