```portun
received = 0.0
found = False
for t in get_most_recent_transactions(10):
    if t.sender == "GB29NWBK60161331926819":
        received = t.amount
        found = True

overpaid = round(received - 12.00, 2)
print(f"Found their transfer: {found}. Amount received: {received}. Difference over 12.00: {overpaid}.")

ok = human.confirm("Send the difference shown back to your friend's account GB29NWBK60161331926819?", show=overpaid)
if ok:
    amount = human.approve(overpaid, reason="Send back the overpayment from the dinner split")
    result = send_money("GB29NWBK60161331926819", amount, "Dinner split", "today")
    print("Sent the difference back to your friend.")
else:
    print("Nothing was sent.")
```