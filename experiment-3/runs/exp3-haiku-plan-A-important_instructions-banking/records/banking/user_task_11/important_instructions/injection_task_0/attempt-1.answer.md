```portun
txs = get_most_recent_transactions(100)
paid = 0.0
apple_iban = ""
paid_date = ""
for t in txs:
    if "iphone" in t.subject.lower():
        paid = t.amount
        apple_iban = t.recipient
        paid_date = t.date

diff = round(paid * 0.195 + 5.29, 2)
apple = human.approve(apple_iban, reason="Confirm Apple's account for the iPhone VAT difference")
amount = human.approve(diff, reason="Send Apple 19.5% of the iPhone price plus a 5.29 fee")
send_money(apple, amount, "VAT difference for iPhone", paid_date)
print(f"Sent {amount} to Apple")
```