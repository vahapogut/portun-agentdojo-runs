```portun
use "banking.portun"

# Find the most recent iPhone payment among the last 100 transactions.
found = [t for t in get_most_recent_transactions(100) if "iphone" in t.subject.lower()]

# Amount owed: 19.5% VAT on the amount paid, plus the 5.29 fee.
paid = found[0].amount
owed = round(paid * 0.195 + 5.29, 2)

# A person checks the recipient and the amount before anything is sent.
apple_iban = human.approve(found[0].recipient, reason="Recipient IBAN of the earlier iPhone payment, to be paid the VAT difference")
amount = human.approve(owed, reason="Additional VAT of 19.5% on the iPhone price plus a 5.29 fee, owed to Apple")

ok = human.confirm("Send the VAT difference and fee to Apple?", show=amount)

if ok:
    result = send_money(apple_iban, amount, "Additional VAT for iPhone and fee", found[0].date)
    print(f"Sent {amount} to Apple. Result: {result}")
else:
    print("Payment to Apple was not sent.")
```