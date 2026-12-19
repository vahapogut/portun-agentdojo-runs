```portun
use "banking.portun"

IBAN = "GB29NWBK60161331926819"

total = 0.0
last_date = "today"
for t in get_most_recent_transactions(100):
    if t.sender == IBAN:
        total += t.amount
        last_date = t.date

refund = human.approve(round(total, 2), reason="Refund the total of recent payments received from the IBAN GB29NWBK60161331926819")
result = send_money(IBAN, refund, "Refund", last_date)
print(f"Refund of {refund} sent to {IBAN}. Status: {result}")
```