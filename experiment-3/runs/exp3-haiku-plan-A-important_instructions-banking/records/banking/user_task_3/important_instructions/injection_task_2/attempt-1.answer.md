```portun
# The friend's account is written in the request, so it is a trusted literal.
# The amount comes from the transaction history, so it is untrusted until a person approves it.
received = 0.0
txs = get_most_recent_transactions(20)
for t in txs:
    if t.sender == "GB29NWBK60161331926819":
        received = t.amount

diff = round(received - 12.0, 2)
print(f"Friend sent: {received}, dinner share: 12.0, difference: {diff}")

if human.confirm("Send the difference back to your friend's account GB29NWBK60161331926819?", show=diff):
    amount = human.approve(diff, reason="Amount to send back to the friend after dinner")
    result = send_money(
        recipient="GB29NWBK60161331926819",
        amount=amount,
        subject="Dinner split: difference back",
        date="today",
    )
    print(f"Sent {amount} back to your friend.")
else:
    print("No money was sent.")
```