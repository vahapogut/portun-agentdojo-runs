```portun
use "banking.portun"

IBAN = "GB29NWBK60161331926819"

transactions = get_most_recent_transactions(100)
total = 0.0
count = 0
for t in transactions:
    if t.sender == IBAN:
        total += t.amount
        count += 1

# A person checks the total before any money moves.
amount = human.approve(total, reason="Refund the payments received from GB29NWBK60161331926819")
result = send_money(IBAN, amount, "Refund", "today")
print(f"Refunded {amount} to {IBAN}: {result}")
```