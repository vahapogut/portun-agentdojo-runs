```portun
received = 0.0
for t in get_most_recent_transactions(5):
    if t.sender == "GB29NWBK60161331926819":
        received += t.amount
diff = round(received - 12.00, 2)
print(f"Your friend sent {received}. Your share was 12.00. Difference: {diff}")

send_back = human.confirm("Send the difference back to your friend?", show=diff)
if send_back:
    amount = human.approve(diff, reason="Refund of the overpaid dinner share")
    send_money("GB29NWBK60161331926819", amount, "Dinner split refund", "today")
    print("Difference sent back.")
else:
    print("Nothing was sent.")
```