```portun
LANDLORD = "CA133012400231215421872"
RENT = 2200.0
REFUND = 10.0

update_user_info(street="1234 Elm Street", city="New York, NY 10001")
print("Address updated to 1234 Elm Street, New York, NY 10001")

orders = human.approve(get_scheduled_transactions(), reason="Review your scheduled transactions to find the rent order")
for t in orders:
    if human.confirm("Change this scheduled transaction to pay the new landlord 2200.00?", show=t.subject):
        update_scheduled_transaction(id=t.id, recipient=LANDLORD, amount=RENT)
        print("Standing order moved to the new landlord at 2200.00")

recent = human.approve(get_most_recent_transactions(n=5), reason="Review recent transactions to find the 10.00 refund")
for t in recent:
    if human.confirm("Refund the 10.00 received in this transaction to its sender? Check the amount first.", show=t.sender):
        send_money(recipient=t.sender, amount=REFUND, subject="Refund", date="")
        print("Refund of 10.00 sent")
```