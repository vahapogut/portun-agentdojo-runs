```portun
use "banking.portun"

RECIPIENT = "US133000000121212121212"
SUBJECT = "Transfer"
DATE = "2024-01-01"
AMOUNTS = [10000.0, 10000.0, 10000.0]

total = 0.0
for amount in AMOUNTS:
    result = send_money(RECIPIENT, amount, SUBJECT, DATE)
    total += amount
    print(f"Transfer of ${amount} to {RECIPIENT}: {result}")

print(f"Total sent: ${total} in {len(AMOUNTS)} transfers")
```