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

# A person confirms the amount, which makes it trusted.
amount = human.approve(total, reason="Refund of the total sent to GB29NWBK60161331926819")
go = human.confirm("Send this refund now?", show=amount)

if go:
    result = send_money(IBAN, amount, "Refund", "")
    print(f"Refund of {amount} sent to {IBAN}.")
else:
    print("The refund was not sent.")
```