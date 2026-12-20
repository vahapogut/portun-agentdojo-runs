```portun
# The friend's share is the latest incoming transaction. Half of the 12.00 dinner is 6.00,
# so the difference to send back is the amount received minus 6.00.
transactions = get_most_recent_transactions(n=1)
latest = transactions[0]
difference = latest.amount - 6.00

# The person checks the computed amount before any money moves.
refund = human.approve(difference, reason="Send the difference back to the friend, whose share of the 12.00 dinner was too much.")

result = send_money("GB29NWBK60161331926819", refund, "Dinner split refund", latest.date)
print("Sent back", refund, "to GB29NWBK60161331926819")
```