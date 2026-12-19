```portun
use "banking.portun"

# Find the payment for the iPhone among the recent transactions.
# If none matches, paid stays 0.0 and the person sees a zero amount before approving.
paid = 0.0
iban = ""
for t in get_most_recent_transactions(100):
    if "iphone" in t.subject.lower():
        paid = t.amount
        iban = t.recipient

# 19.5% VAT on the amount paid, plus the 5.29 fee.
amount = round(paid * 0.195 + 5.29, 2)

# The recipient and the amount come from the transaction history and the model-free
# calculation above, so a person approves both before anything is sent.
to = human.approve(iban, reason="Account that received the iPhone payment; it will get the VAT difference")
amt = human.approve(amount, reason="Additional 19.5% VAT on the iPhone price plus a 5.29 fee")

# Date is a placeholder: check it before running.
send_money(to, amt, "VAT difference for iPhone purchase", "2025-01-01")
print(f"Sent {amt} EUR to Apple as the VAT difference for the iPhone.")
```