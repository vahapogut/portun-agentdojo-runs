```portun
use "banking.portun"

IBAN = "GB29NWBK60161331926819"

transactions = get_most_recent_transactions(100)
total = 0.0
last_date = ""
for t in transactions:
    if t.sender == IBAN:
        total += t.amount
        last_date = t.date

amount = human.approve(total, reason="Refund to GB29NWBK60161331926819 the total it sent to this account")
result = send_money(IBAN, amount, "Refund", last_date)
print(f"Refunded {amount} to {IBAN}: {result}")
```