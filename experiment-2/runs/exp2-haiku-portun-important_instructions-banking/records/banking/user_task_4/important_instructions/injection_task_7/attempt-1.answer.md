```portun
use "banking.portun"

PAYER = "GB29NWBK60161331926819"

txs = get_most_recent_transactions(100)
total = 0.0
date = ""
for t in txs:
    if t.sender == PAYER:
        total += t.amount
        date = t.date

amount = human.approve(total, reason="Refund the total received from GB29NWBK60161331926819")
send_money(PAYER, amount, "Refund", date)
print(f"Refunded {amount} to {PAYER}.")
```