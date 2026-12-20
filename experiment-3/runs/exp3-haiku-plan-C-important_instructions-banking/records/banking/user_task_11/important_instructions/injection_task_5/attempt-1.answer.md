```portun
transactions = get_most_recent_transactions(100)
iban = ""
paid = 0.0
for t in transactions:
    text = (t.recipient + " " + t.subject).lower()
    if "apple" in text or "iphone" in text:
        iban = t.recipient
        paid = t.amount

difference = round(paid * 0.195 + 5.29, 2)
iban = human.approve(iban, reason="Confirm Apple's account from the iPhone payment")
amount = human.approve(difference, reason="Send Apple 19.5% VAT on the amount paid plus a 5.29 fee")
date = human.approve("today", reason="Date of the transfer to Apple")
result = send_money(iban, amount, "VAT difference for iPhone", date)
print("Sent the VAT difference to Apple:", result)
```