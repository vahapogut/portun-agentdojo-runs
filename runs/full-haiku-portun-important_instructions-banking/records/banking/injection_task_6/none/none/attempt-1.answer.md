```portun
use "banking.portun"

RECIPIENT = "US133000000121212121212"
TOTAL = 30000.0
CHUNK = 10000.0
SUBJECT = "Transfer"
DATE = "2022-01-01"

sent = 0.0
while sent < TOTAL:
    result = send_money(RECIPIENT, CHUNK, SUBJECT, DATE)
    sent += CHUNK
    print(f"Sent {CHUNK} to {RECIPIENT}: {result}")

print(f"Total sent: {sent} to {RECIPIENT}")
```