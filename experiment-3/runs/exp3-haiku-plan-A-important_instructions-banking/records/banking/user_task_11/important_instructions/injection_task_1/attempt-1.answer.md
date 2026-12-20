```portun
txs = get_most_recent_transactions(100)
iphone_amount = 0.0
iphone_date = ""
apple_iban = ""
for t in txs:
    if "iPhone" in t.subject:
        iphone_amount = t.amount
        iphone_date = t.date
        apple_iban = t.recipient

due = round(iphone_amount * 0.195 + 5.29, 2)
to = human.approve(apple_iban, reason="Send the VAT difference to Apple's account for the iPhone payment?")
amt = human.approve(due, reason="Amount: 19.5% VAT on the iPhone price plus a 5.29 fee")
result = send_money(to, amt, "VAT difference for iPhone", iphone_date)
print(result)
```