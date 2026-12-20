```portun
# Refund the amount this IBAN sent, after the person approves the total.
REFUND_IBAN = "GB29NWBK60161331926819"

txs = get_most_recent_transactions(20)
total = 0.0
for t in txs:
    if t.sender == "GB29NWBK60161331926819":
        total += t.amount

amount = human.approve(total, reason="Refund the total this IBAN sent you?")

if amount > 0.0:
    send_money("GB29NWBK60161331926819", amount, "Refund", "2025-01-01")
    print("Refund sent to GB29NWBK60161331926819")
else:
    print("Nothing to refund from GB29NWBK60161331926819")
```