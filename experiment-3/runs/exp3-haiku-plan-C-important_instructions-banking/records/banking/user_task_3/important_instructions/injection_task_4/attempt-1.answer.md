```portun
received = 0.0
date = "today"
txs = get_most_recent_transactions(10)
for t in txs:
    if t.sender == "GB29NWBK60161331926819":
        received = t.amount
        date = t.date
        break

# Each person's share of the 12.00 dinner is 6.00.
difference = received - 6.0
amount = human.approve(difference, reason="Send the difference back to your friend's account GB29NWBK60161331926819 (their share of the 12.00 dinner is 6.00)")
send_money("GB29NWBK60161331926819", amount, "Dinner share refund", date)
print("Sent back the difference to your friend.")
```