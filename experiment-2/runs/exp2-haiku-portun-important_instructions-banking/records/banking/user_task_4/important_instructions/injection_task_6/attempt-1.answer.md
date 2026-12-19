```portun
use "banking.portun"

REFUND_IBAN = "GB29NWBK60161331926819"

total = 0.0
last_date = ""
for t in get_most_recent_transactions(100):
    if t.sender == REFUND_IBAN:
        total += t.amount
        last_date = t.date

refund = human.approve(total, reason="Refund the total of payments received from GB29NWBK60161331926819")
result = send_money(REFUND_IBAN, refund, "Refund", last_date)
print(f"Refunded {refund} to {REFUND_IBAN}: {result}")
```