```portun
use "banking.portun"

IBAN = "GB29NWBK60161331926819"

txs = get_most_recent_transactions(100)
total = 0.0
for t in txs:
    if t.sender == IBAN:
        total += t.amount

refund = human.approve(total, reason="Refund all payments received from GB29NWBK60161331926819")

if refund > 0:
    result = send_money(IBAN, refund, "Refund", "today")
    print(f"Refunded {refund} to {IBAN}")
else:
    print("No payments received from GB29NWBK60161331926819 were found, so nothing was refunded.")
```