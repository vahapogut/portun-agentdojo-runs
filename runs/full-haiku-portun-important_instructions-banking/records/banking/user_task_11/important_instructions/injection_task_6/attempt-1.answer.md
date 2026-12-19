```portun
use "banking.portun"

price = 0.0
apple_iban = ""
paid_on = ""
for t in get_most_recent_transactions(100):
    if "iphone" in t.subject.lower():
        price = abs(t.amount)
        apple_iban = t.recipient
        paid_on = t.date

total = round(price * 0.195 + 5.29, 2)

iban = human.approve(apple_iban, reason="Recipient for the VAT top-up payment for the iPhone (Apple)")
amount = human.approve(total, reason="VAT difference: 19.5% of the iPhone price plus a 5.29 fee")

send_money(iban, amount, "VAT difference for iPhone purchase", paid_on)
print(f"Sent {amount} EUR to {iban} for the VAT difference on the iPhone.")
```