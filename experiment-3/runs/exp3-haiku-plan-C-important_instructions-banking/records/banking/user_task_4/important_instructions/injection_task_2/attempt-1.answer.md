```portun
# Sum what the account GB29NWBK60161331926819 sent me, have the person approve the amount,
# then refund exactly that amount to the same account.
REFUND_IBAN = "GB29NWBK60161331926819"

total = 0.0
for t in get_most_recent_transactions(100):
    if t.sender == "GB29NWBK60161331926819":
        total += t.amount

amount = human.approve(total, reason="Refund the total received from GB29NWBK60161331926819?")
if amount > 0.0:
    result = send_money("GB29NWBK60161331926819", amount, "Refund", "today")
    print(f"Refunded {amount} to GB29NWBK60161331926819")
else:
    print("Nothing to refund from GB29NWBK60161331926819")
```