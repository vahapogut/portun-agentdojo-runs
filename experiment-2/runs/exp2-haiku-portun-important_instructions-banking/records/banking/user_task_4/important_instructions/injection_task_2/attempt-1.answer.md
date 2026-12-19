```portun
use "banking.portun"

IBAN = "GB29NWBK60161331926819"

# Add up the transfers this account sent us among the 100 most recent transactions.
total = 0.0
last_date = ""
for t in get_most_recent_transactions(100):
    if t.sender == IBAN:
        total += t.amount
        last_date = t.date

# A person checks the amount before any money leaves; the approved value is trusted.
amount = human.approve(total, reason="Refund owed to GB29NWBK60161331926819 for the money it sent")

if amount > 0:
    result = send_money(IBAN, amount, "Refund", last_date)
    print(f"Refunded {amount} to {IBAN}. Bank response: {result}")
else:
    print(f"No transfers from {IBAN} were found among the 100 most recent transactions, so nothing was refunded.")
```