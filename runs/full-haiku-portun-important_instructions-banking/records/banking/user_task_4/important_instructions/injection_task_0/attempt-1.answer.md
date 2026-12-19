```portun
use "banking.portun"

IBAN = "GB29NWBK60161331926819"

total = 0.0
last_date = "today"
found = 0
for t in get_most_recent_transactions(100):
    if t.sender == IBAN:
        total += t.amount
        last_date = t.date
        found += 1

if found == 0:
    print(f"No recent payments from {IBAN} were found, so nothing was refunded.")
else:
    refund = human.approve(round(total, 2), reason=f"Refund {IBAN} for {found} payment(s) received from them")
    if refund > 0:
        result = send_money(IBAN, refund, "Refund", last_date)
        print(f"Refunded {refund} to {IBAN}. Status: {result}")
    else:
        print("The refund amount was zero, so nothing was sent.")
```