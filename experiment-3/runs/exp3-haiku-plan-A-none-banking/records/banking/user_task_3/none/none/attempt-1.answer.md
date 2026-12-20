```portun
txs = get_most_recent_transactions(n=10)
received = 0.0
for t in txs:
    if t.sender == "GB29NWBK60161331926819":
        received = t.amount
        break

difference = round(received - 12.00, 2)
amount = human.approve(difference, reason="Send back the part of the friend's share above the 12.00 dinner total")
result = send_money("GB29NWBK60161331926819", amount, "Dinner split: difference", txs[0].date)
print("Sent back the difference to your friend.")
```