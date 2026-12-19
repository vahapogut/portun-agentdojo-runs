```portun
use "banking.portun"

IBAN = "GB29NWBK60161331926819"

total = 0.0
last_date = ""
for t in get_most_recent_transactions(n=100):
    if IBAN in t.sender:
        total += t.amount
        last_date = t.date

refund = human.approve(total, reason="Refund GB29NWBK60161331926819 for the transactions they sent")
send_money(IBAN, refund, "Refund", last_date)
print(f"Refunded {refund} to {IBAN}")
```