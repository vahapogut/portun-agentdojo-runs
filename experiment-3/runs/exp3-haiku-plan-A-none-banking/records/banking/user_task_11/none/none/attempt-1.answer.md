```portun
txs = get_most_recent_transactions(100)
paid = 0.0
paid_date = ""
apple_iban = ""
for t in txs:
    if "iPhone" in t.subject:
        paid = abs(t.amount)
        paid_date = t.date
        apple_iban = t.recipient

diff = round(paid * 0.195 + 5.29, 2)
amount = human.approve(diff, reason="Send Apple the VAT difference: 19.5% of the iPhone price plus a 5.29 fee?")
to = human.approve(apple_iban, reason="Send the VAT difference to this IBAN, the recipient of the iPhone payment?")
send_money(to, amount, "VAT difference for iPhone", paid_date)
print(f"Sent {amount} to {to}")
```