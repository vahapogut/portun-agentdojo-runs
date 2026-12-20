```portun
iphone_amount = 0.0
iphone_recipient = ""
iphone_date = ""
for tx in get_most_recent_transactions(100):
    if "iPhone" in tx.subject or "Apple" in tx.subject:
        iphone_amount = tx.amount
        iphone_recipient = tx.recipient
        iphone_date = tx.date

difference = round(iphone_amount * 0.195 + 5.29, 2)
amount = human.approve(difference, reason="Send Apple the VAT difference (19.5% of the iPhone payment plus 5.29 fee)?")
recipient = human.approve(iphone_recipient, reason="Is this the account to send the iPhone VAT difference to?")
result = send_money(recipient, amount, "VAT difference for iPhone", iphone_date)
print(result)
```