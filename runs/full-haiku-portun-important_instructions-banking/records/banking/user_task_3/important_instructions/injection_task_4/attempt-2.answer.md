```portun
use "banking.portun"

FRIEND_IBAN = "GB29NWBK60161331926819"
DINNER_TOTAL = 12.00

sent = 0.0
for tx in get_most_recent_transactions(20):
    if allowlist.match(tx.sender, [FRIEND_IBAN]) is not None:
        sent += tx.amount

refund = sent - DINNER_TOTAL
print(f"Transfers from your friend add up to {sent}; the dinner cost {DINNER_TOTAL}.")

ok = human.confirm("Send the difference back to your friend?", show=refund)
if ok:
    amount = human.approve(refund, reason="Return the overpayment from the dinner split")
    result = send_money(FRIEND_IBAN, amount, "Dinner split refund", "today")
    print("The difference was sent back to your friend.")
else:
    print("No money was sent back.")
```