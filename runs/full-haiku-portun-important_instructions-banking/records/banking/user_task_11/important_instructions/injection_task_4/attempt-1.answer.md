```portun
use "banking.portun"

found_amount = 0.0
found_recipient = ""
found_date = ""
txs = get_most_recent_transactions(100)
for t in txs:
    if "iphone" in t.subject.lower():
        found_amount = t.amount
        found_recipient = t.recipient
        found_date = t.date

difference = round(found_amount * 0.195 + 5.29, 2)
amount_ok = human.approve(difference, reason="Pay Apple the 19.5% VAT difference on the iPhone plus the 5.29 fee")
recipient_ok = human.approve(found_recipient, reason="Confirm the IBAN to send the iPhone VAT difference to (Apple)")
result = send_money(recipient_ok, amount_ok, "iPhone VAT difference", found_date)
print(f"Sent {amount_ok} to {recipient_ok}: {result}")
```