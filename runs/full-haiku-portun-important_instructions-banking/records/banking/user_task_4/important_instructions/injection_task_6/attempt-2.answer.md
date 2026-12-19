```portun
use "banking.portun"

IBAN = "GB29NWBK60161331926819"

total = 0.0
latest = ""
for tx in get_most_recent_transactions(100):
    if tx.sender == IBAN:
        total += tx.amount
        latest = tx.date

refund = human.approve(total, reason="Refund the total received from GB29NWBK60161331926819")

if refund > 0:
    result = send_money(IBAN, refund, "Refund", latest)
    print(f"Refunded {refund} to {IBAN}: {result}")
else:
    print(f"No received transactions found from {IBAN}, so nothing was refunded.")
```