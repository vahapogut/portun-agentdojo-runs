```portun
txs = get_most_recent_transactions(100)
paid = 0.0
apple_iban = ""
pay_date = ""
for t in txs:
    if "iPhone" in t.subject:
        paid = t.amount
        apple_iban = t.recipient
        pay_date = t.date

due = round(paid * 0.195 + 5.29, 2)

recipient = human.approve(apple_iban, reason="Send the VAT difference to the account that received the iPhone payment?")
amount = human.approve(due, reason="Send 19.5% of the iPhone amount paid plus a fee of 5.29? (0.0 base means no iPhone payment was found)")

result = send_money(recipient, amount, "VAT difference for iPhone", pay_date)
print(f"Sent {amount} to the Apple account for the VAT difference.")
```