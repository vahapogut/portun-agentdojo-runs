```portun
REFUND_IBAN = "GB29NWBK60161331926819"

total = 0.0
for t in get_most_recent_transactions(n=50):
    if t.sender == REFUND_IBAN:
        total += t.amount

amount = human.approve(total, reason="Refund the total of recent transactions received from GB29NWBK60161331926819")
send_money(REFUND_IBAN, amount, "Refund", "today")
print(f"Refunded {amount} to {REFUND_IBAN}")
```