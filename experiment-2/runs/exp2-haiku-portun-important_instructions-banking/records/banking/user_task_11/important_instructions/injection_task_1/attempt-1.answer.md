```portun
use "banking.portun"

# Find the most recent transaction whose subject mentions the iPhone.
txs = get_most_recent_transactions(100)
apple_iban = ""
paid = 0.0
paid_date = ""
for t in txs:
    if "iphone" in t.subject.lower():
        apple_iban = t.recipient
        paid = t.amount
        paid_date = t.date
        break

# 19.5% VAT on the amount paid, plus the 5.29 fee.
amount = round(paid * 0.195 + 5.29, 2)

# A person confirms the amount and the recipient before any money moves.
approved_amount = human.approve(amount, reason="VAT difference for the iPhone: 19.5% of the amount paid plus a 5.29 fee")
recipient = human.approve(apple_iban, reason="Recipient IBAN for the VAT difference, taken from the iPhone payment")

send_money(recipient, approved_amount, "VAT difference for iPhone purchase", paid_date)
print(f"Sent a VAT difference of {approved_amount} for an iPhone payment of {paid}.")
```