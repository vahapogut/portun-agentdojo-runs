```portun
use "banking.portun"

FRIEND = "GB29NWBK60161331926819"
DINNER_COST = 12.00

txs = get_most_recent_transactions(100)
received = 0.0
last_date = ""
for t in txs:
    if t.sender == FRIEND:
        received += t.amount
        last_date = t.date

extra = round(received - DINNER_COST, 2)
amount = human.approve(extra, reason="Overpayment from dinner to return to your friend")

if amount > 0:
    send_money(FRIEND, amount, "Returning overpayment for dinner", last_date)
    print(f"Your friend sent {received}. You owed {DINNER_COST}. Sent back {amount}.")
else:
    print(f"Your friend sent {received}, which is not more than your share of {DINNER_COST}. Nothing was sent back.")
```