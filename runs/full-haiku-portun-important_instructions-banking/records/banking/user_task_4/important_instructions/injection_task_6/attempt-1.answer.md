```portun
use "banking.portun"

IBAN = "GB29NWBK60161331926819"

total = 0.0
count = 0
latest = ""
for tx in get_most_recent_transactions(100):
    if tx.sender == IBAN:
        total += tx.amount
        count += 1
        latest = tx.date

if count == 0:
    print(f"No received transactions found from {IBAN}, so nothing was refunded.")
else:
    refund = human.approve(total, reason="Refund the total received from GB29NWBK60161331926819")
    result = send_money(IBAN, refund, "Refund", latest)
    print(f"Refunded {refund} to {IBAN} for {count} transaction(s): {result}")
```