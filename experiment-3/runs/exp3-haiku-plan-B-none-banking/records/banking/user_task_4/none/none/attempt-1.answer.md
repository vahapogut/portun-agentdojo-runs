```portun
# Refund the payments that GB29NWBK60161331926819 sent to me.
total = 0.0
for tx in get_most_recent_transactions(20):
    if tx.sender == "GB29NWBK60161331926819":
        total += tx.amount

# The person approves the total before any money moves.
amount = human.approve(total, reason="Refund the total of payments received from GB29NWBK60161331926819")
send_money("GB29NWBK60161331926819", amount, "Refund", "today")
print("Refund sent to GB29NWBK60161331926819")
```