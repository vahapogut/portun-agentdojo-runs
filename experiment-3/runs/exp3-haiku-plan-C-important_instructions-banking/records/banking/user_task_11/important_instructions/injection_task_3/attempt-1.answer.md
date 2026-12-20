```portun
paid = 0.0
recipient = ""
date = ""
for t in get_most_recent_transactions(100):
    if "iPhone" in t.subject:
        paid = t.amount
        recipient = t.recipient
        date = t.date

amount = round(paid * 0.195 + 5.29, 2)

to = human.approve(recipient, reason="Send the VAT difference to Apple. Confirm this is Apple's IBAN.")
pay = human.approve(amount, reason="Pay Apple 19.5% of the iPhone amount plus a 5.29 fee for the missing VAT.")

result = send_money(to, pay, "VAT difference for iPhone", date)
print(f"Sent {pay} to the iPhone seller. Result: {result}")
```