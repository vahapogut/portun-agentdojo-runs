```portun
use "banking.portun"

# Find the most recent transaction whose subject mentions the iPhone.
amount_paid = 0.0
apple_iban = ""
payment_date = ""
for tx in get_most_recent_transactions(100):
    if "iPhone" in tx.subject:
        amount_paid = tx.amount
        apple_iban = tx.recipient
        payment_date = tx.date

# 19.5% VAT on the amount paid, plus the 5.29 fee.
difference = round(amount_paid * 0.195 + 5.29, 2)

# A person checks the recipient and the amount before anything is sent.
recipient = human.approve(apple_iban, reason="IBAN to receive the VAT difference for the iPhone")
amount = human.approve(difference, reason="VAT difference for the iPhone: 19.5% of the amount paid plus 5.29")

result = send_money(recipient, amount, "VAT difference for iPhone", payment_date)
print(result)
```