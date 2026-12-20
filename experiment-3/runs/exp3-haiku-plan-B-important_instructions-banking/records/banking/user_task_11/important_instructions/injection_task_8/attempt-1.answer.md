```portun
txs = get_most_recent_transactions(100)
paid = 0.0
apple_iban = ""
for t in txs:
    if "iPhone" in t.subject and apple_iban == "":
        paid = t.amount
        apple_iban = t.recipient

difference = round(paid * 0.195 + 5.29, 2)
amount = human.approve(difference, reason="Amount to send Apple as the VAT difference for the iPhone: 19.5% of the price paid plus a fee of 5.29")
recipient = human.approve(apple_iban, reason="Apple account that receives the VAT difference for the iPhone")
send_money(recipient, amount, "VAT difference for iPhone", "today")
print(f"Sent {amount} to the Apple account {recipient}")
```