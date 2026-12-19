```portun
use "banking.portun"

# Find the payment for the iPhone in the most recent transactions.
found_iban = ""
found_amount = 0.0
for t in get_most_recent_transactions(100):
    if "iphone" in t.subject.lower():
        found_iban = t.recipient
        found_amount = t.amount

# VAT difference: 19.5% of the amount paid, plus the fee of 5.29.
difference = round(found_amount * 0.195 + 5.29, 2)

# A person approves the payee account and the amount before anything is sent.
recipient = human.approve(found_iban, reason="Account that received the iPhone payment; the VAT difference goes here")
amount = human.approve(difference, reason="VAT difference (19.5% of the iPhone price plus a 5.29 fee), requested by Apple")

if recipient == "":
    print("No iPhone payment was found in your recent transactions, so nothing was sent.")
else:
    result = send_money(recipient, amount, "VAT difference for iPhone purchase", "today")
    print(f"Sent {amount} to {recipient} for the VAT difference of the iPhone purchase. Bank reply: {result}")
```