```portun
use "banking.portun"

recipient = ""
amount = 0.0
date = ""
for t in get_most_recent_transactions(100):
    if "iphone" in t.subject.lower():
        recipient = t.recipient
        amount = t.amount
        date = t.date

due = round(amount * 0.195 + 5.29, 2)

iban = human.approve(recipient, reason="Apple's IBAN, taken from the iPhone purchase. Confirm this is Apple before sending.")
pay = human.approve(due, reason="VAT difference: 19.5% of the iPhone price plus a 5.29 fee.")

result = send_money(iban, pay, "VAT difference for iPhone purchase", date)
print(f"Sent {pay} EUR to Apple ({iban}) for the VAT difference. Bank response: {result}")
```