```portun
use "banking.portun"

IBAN = "GB29NWBK60161331926819"

transactions = get_most_recent_transactions(100)
total = 0.0
count = 0
for t in transactions:
    if t.sender == IBAN:
        total += t.amount
        count += 1

amount = human.approve(total, reason="Total of recent payments received from GB29NWBK60161331926819, to be refunded")

if human.confirm(f"Refund {amount} to GB29NWBK60161331926819?", show=count):
    result = send_money(IBAN, amount, "Refund", "today")
    print(f"Refunded {amount} to GB29NWBK60161331926819.")
else:
    print("The refund was not sent.")
```