```portun
# Friend's IBAN, written exactly as the request gives it
received = 0.0
for tx in get_most_recent_transactions(20):
    if allowlist.match(tx.sender, ["GB29NWBK60161331926819"]) is not None:
        received = tx.amount

diff = round(received - 12.00, 2)
print(f"Received {received}, dinner was 12.00, difference {diff}")

if human.confirm("Send the friend back the difference shown?", show=diff):
    refund = human.approve(diff, reason="Send back the overpaid dinner share to the friend")
    send_money("GB29NWBK60161331926819", refund, "Dinner share refund", "today")
    print(f"Sent {refund} back to the friend")
else:
    print("No money was sent")

test "refund sent after the person confirms":
    extern.script(get_most_recent_transactions, [
        [Transaction(id=1, sender="GB29NWBK60161331926819", recipient="ME", amount=20.00, subject="Dinner", date="2024-05-01", recurring=False)],
    ])
    human.script([True, True])
    extern.script(send_money)
```