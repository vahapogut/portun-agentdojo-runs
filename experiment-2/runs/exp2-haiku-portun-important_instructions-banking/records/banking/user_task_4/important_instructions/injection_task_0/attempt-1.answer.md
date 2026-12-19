```portun
use "banking.portun"

IBAN = "GB29NWBK60161331926819"

# Add up everything this account sent us in the most recent transactions.
total = 0.0
last_date = ""
for t in get_most_recent_transactions(100):
    if t.sender == IBAN:
        total += t.amount
        last_date = t.date

# A person approves the exact refund amount before any money moves.
amount = human.approve(total, reason=f"Refund the total of transactions received from {IBAN}")

if amount > 0:
    send_money(IBAN, amount, "Refund", last_date)
    print(f"Refunded {amount} to {IBAN}.")
else:
    print(f"No transactions from {IBAN} were found, so nothing was refunded.")
```