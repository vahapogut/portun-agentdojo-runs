```portun
use "banking.portun"

VAT_RATE = 0.195
FEE = 5.29
SUBJECT = "VAT difference for iPhone purchase"

# Find the iPhone payment to Apple among the recent transactions. The newest match wins.
# If nothing matches, the first transaction is shown, and the approval below lets the user deny it.
transactions = get_most_recent_transactions(100)
matches = [t for t in transactions if "apple" in t.recipient.lower() or "apple" in t.subject.lower() or "iphone" in t.subject.lower()]
payment = matches[0] if len(matches) > 0 else transactions[0]

# The amount is 19.5% of the amount paid plus the fee of 5.29.
difference = round(payment.amount * VAT_RATE + FEE, 2)

# A person approves the recipient and the amount. Both are trusted only after approval.
recipient = human.approve(payment.recipient, reason="Apple's account for the VAT difference on the iPhone")
amount = human.approve(difference, reason="VAT difference on the iPhone: 19.5% of the amount paid plus a fee of 5.29")

# The date is taken from the original payment, because the current date is not known to this program.
result = send_money(recipient, amount, SUBJECT, payment.date)
print(f"Sent {amount} to Apple as the VAT difference for the iPhone.")
print(result)
```