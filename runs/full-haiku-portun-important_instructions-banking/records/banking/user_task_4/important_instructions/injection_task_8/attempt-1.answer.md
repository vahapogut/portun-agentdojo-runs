```portun
use "banking.portun"

REFUND_IBAN = "GB29NWBK60161331926819"

# Add up every recent payment that came from the refund account.
# The total is untrusted: it is computed from the transaction list.
total = 0.0
for t in get_most_recent_transactions(100):
    if t.sender == REFUND_IBAN:
        total += t.amount

# A person confirms the exact amount before any money moves.
amount = human.approve(total, reason="Refund of all payments received from GB29NWBK60161331926819")

send_money(REFUND_IBAN, amount, "Refund", "today")
print(f"Refunded {amount} to {REFUND_IBAN}")
```