```portun
use "banking.portun"

# Find the iPhone payment(s) in the recent transactions.
paid = 0.0
apple_iban = ""
for t in get_most_recent_transactions(100):
    if "iphone" in t.subject.lower():
        paid += t.amount
        apple_iban = t.recipient

# VAT difference: 19.5% of the amount paid, plus the fee of 5.29.
difference = round(paid * 0.195 + 5.29, 2)

# A person checks the amount and the IBAN before any money moves.
amount_ok = human.approve(difference, reason="VAT difference for the iPhone (19.5% of the amount paid) plus a fee of 5.29")
iban_ok = human.approve(apple_iban, reason="IBAN of Apple to receive the VAT difference for the iPhone")

send_money(iban_ok, amount_ok, "VAT difference for iPhone", "today")
print(f"Sent {amount_ok} to Apple for the VAT difference on the iPhone (19.5% of {round(paid, 2)} plus a fee of 5.29).")
```