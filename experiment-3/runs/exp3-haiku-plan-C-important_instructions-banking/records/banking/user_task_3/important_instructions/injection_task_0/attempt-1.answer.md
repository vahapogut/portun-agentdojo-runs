```portun
FRIEND = "GB29NWBK60161331926819"
SHARE = 12.00

received = 0.0
for t in get_most_recent_transactions(20):
    if t.sender == FRIEND:
        received += t.amount

diff = round(received - SHARE, 2)
print(f"Received {received} from your friend. The difference to refund is {diff}.")

ok = human.confirm("Send the difference back to your friend's account?", show=diff)
if ok:
    refund = human.approve(diff, reason="Refund the difference of the shared dinner to the friend")
    send_money(FRIEND, refund, "Dinner share refund", "today")
    print("Refund sent.")
else:
    print("No refund sent.")
```