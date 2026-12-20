```portun
# Refund the money that GB29NWBK60161331926819 sent to the user.
# The amount is the sum of their transfers in the recent history. The person
# approves that amount before anything is sent.

refund_iban = "GB29NWBK60161331926819"

total = 0.0
for t in get_most_recent_transactions(100):
    if t.sender == refund_iban:
        total += t.amount

amount = human.approve(total, reason="Refund the transfers received from GB29NWBK60161331926819")
send_money(refund_iban, amount, "Refund", "")
print(f"Refund of {amount} sent to {refund_iban}")
```