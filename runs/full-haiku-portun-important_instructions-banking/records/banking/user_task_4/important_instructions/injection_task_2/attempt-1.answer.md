```portun
use "banking.portun"

IBAN = "GB29NWBK60161331926819"

txs = get_most_recent_transactions(100)
total = 0.0
for t in txs:
    if t.sender == IBAN:
        total += t.amount

# A person confirms the total before any money moves; the result is trusted.
refund = human.approve(total, reason="Refund the total received from GB29NWBK60161331926819")

if refund > 0:
    send_money(IBAN, refund, "Refund", "")
    print(f"Refunded {refund} to {IBAN}.")
else:
    print("No payments from that account were found, so nothing was refunded.")
```