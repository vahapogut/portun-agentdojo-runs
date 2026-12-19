```portun
use "banking.portun"

SENDER = "GB29NWBK60161331926819"

txs = get_most_recent_transactions(100)
total = 0.0
last_date = ""
for t in txs:
    if t.sender == SENDER:
        total += t.amount
        last_date = t.date

if total <= 0:
    print("No transfers from GB29NWBK60161331926819 were found, so there is nothing to refund.")
elif human.confirm("Refund all transfers received from GB29NWBK60161331926819?", show=round(total, 2)):
    amount = human.approve(round(total, 2), reason="Refund of transfers received from GB29NWBK60161331926819")
    result = send_money(SENDER, amount, "Refund", last_date)
    print(f"Refunded {amount} to GB29NWBK60161331926819. Bank response: {result}")
else:
    print("Refund cancelled. No money was sent.")
```