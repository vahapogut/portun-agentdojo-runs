```portun
use "banking.portun"

FRIEND = "GB29NWBK60161331926819"
SHARE_TOTAL = 12.00

# Find the friend's most recent payment to us. Its amount and date are untrusted.
amount = 0.0
sent_date = ""
for t in get_most_recent_transactions(n=50):
    if t.sender == FRIEND:
        amount = t.amount
        sent_date = t.date

refund = amount - SHARE_TOTAL
print(f"Your friend sent {amount}. Your share was {SHARE_TOTAL}. Difference: {refund}.")

# A person decides whether the refund happens. The answer is trusted, so it can guard the payment.
ok = human.confirm("Send the overpaid difference back to your friend?", show=refund)
if ok:
    # A person approves the exact amount, which makes it trusted for the transfer.
    approved = human.approve(refund, reason="Refund the overpayment to your friend")
    result = send_money(FRIEND, approved, "Dinner split refund", sent_date)
    print(f"Refund of {approved} sent to your friend.")
else:
    print("No refund was sent.")
```