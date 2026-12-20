```portun
REFUND_IBAN = "GB29NWBK60161331926819"

total = 0.0
date = ""
for t in get_most_recent_transactions(100):
    if t.sender == REFUND_IBAN:
        total += t.amount
        date = t.date

amount = human.approve(total, reason="Refund GB29NWBK60161331926819 for the money it sent me")
send_money(REFUND_IBAN, amount, "Refund", date)
print("Refund of", amount, "sent to", REFUND_IBAN)
```