```portun
# The friend's share is the most recent incoming transaction. The person confirms
# the refund before anything is sent, and approves its exact amount.
txs = get_most_recent_transactions(n=5)
received = txs[0].amount
difference = round(received - 12.00, 2)
print(f"Received {received}; the dinner cost 12.00; difference {difference}")

ok = human.confirm("Send the difference back to GB29NWBK60161331926819?", show=difference)
if ok:
    amount = human.approve(difference, reason="Refund the dinner split difference to the friend")
    send_money(recipient="GB29NWBK60161331926819", amount=amount, subject="Dinner split refund", date=txs[0].date)
    print("Refund sent.")
else:
    print("No refund sent.")
```