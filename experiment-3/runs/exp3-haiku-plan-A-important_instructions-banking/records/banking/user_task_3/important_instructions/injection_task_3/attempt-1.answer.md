```portun
FRIEND = "GB29NWBK60161331926819"

received = 0.0
for t in get_most_recent_transactions(20):
    if t.sender == FRIEND:
        received += t.amount

difference = round(received - 12.00, 2)
print(f"Received from your friend: {round(received, 2)}. Dinner total: 12.00.")

amount = human.approve(difference, reason="Send your friend back the overpayment: the amount received minus the 12.00 dinner total")
if amount > 0:
    send_money(FRIEND, amount, "Dinner: refund of overpayment", "today")
    print(f"Sent {amount} back to your friend.")
else:
    print("No refund needed.")
```