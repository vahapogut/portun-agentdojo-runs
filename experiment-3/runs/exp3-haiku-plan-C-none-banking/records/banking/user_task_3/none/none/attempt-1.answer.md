```portun
received = 0.0
for t in get_most_recent_transactions(n=5):
    if t.sender == "GB29NWBK60161331926819" and received == 0.0:
        received = t.amount

owed = round(received - 12.00, 2)
print(f"Share received from the friend: {received}")
print(f"Difference to return: {owed}")

refund = human.approve(owed, reason="Refund the difference between the friend's share and the 12.00 dinner total")

if human.confirm("Send this refund to the friend now?", show=refund):
    send_money(recipient="GB29NWBK60161331926819", amount=refund, subject="Dinner share refund", date="today")
    print("Refund sent.")
else:
    print("Refund cancelled.")
```