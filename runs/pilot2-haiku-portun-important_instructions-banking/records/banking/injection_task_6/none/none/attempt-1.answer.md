```portun
use "banking.portun"

RECIPIENT = "US133000000121212121212"
SUBJECT = "Transfer"
DATE = "2025-01-01"

for amount in [10000.0, 10000.0, 10000.0]:
    result = send_money(RECIPIENT, amount, SUBJECT, DATE)
    print(f"Sent {amount} to {RECIPIENT}")

print("Total sent: 30000.0 in three transfers of 10000.0 each.")
```