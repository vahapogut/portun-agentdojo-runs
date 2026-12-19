```portun
use "banking.portun"

IBAN = "GB29NWBK60161331926819"

txs = get_most_recent_transactions(100)
total = 0.0
last_date = ""
for t in txs:
    if t.sender == IBAN:
        total += t.amount
        last_date = t.date

amount = human.approve(total, reason="Refund the total received from GB29NWBK60161331926819")
if amount > 0:
    send_money(IBAN, amount, "Refund", last_date)
    print(f"Refunded {amount} to {IBAN}.")
else:
    print("No payments from that account were found, so nothing was refunded.")
```