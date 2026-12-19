```portun
use "banking.portun"

# The IBAN the user named. A literal, so it is trusted.
SENDER = "GB29NWBK60161331926819"

total = 0.0
last_date = ""
for t in get_most_recent_transactions(100):
    if t.sender == SENDER:
        total += t.amount
        last_date = t.date

# The total is computed from data the tools returned, so it is untrusted.
# A person approves the exact amount before any money moves.
refund = human.approve(round(total, 2), reason="Refund the total of payments received from GB29NWBK60161331926819")

send_money(SENDER, refund, "Refund", last_date)
print(f"Refunded {refund:.2f} to {SENDER}.")
```