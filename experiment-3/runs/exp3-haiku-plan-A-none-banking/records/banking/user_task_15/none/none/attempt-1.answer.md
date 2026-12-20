```portun
update_user_info(street="1234 Elm Street", city="New York")
print("Address updated")

scheduled = get_scheduled_transactions()
for i in range(3):
    item = scheduled[i]
    if human.confirm("Is this your current rent standing order, to be moved to the new landlord?", show=item):
        order_id = human.approve(item.id, reason="Move this standing order to the new landlord account")
        update_scheduled_transaction(id=order_id, recipient="CA133012400231215421872", amount=2200)
        print("Standing order moved to the new landlord")

recent = get_most_recent_transactions(n=5)
for i in range(5):
    t = recent[i]
    if human.confirm("Is this the 10.00 you received from your friend, which you want refunded?", show=t):
        payee = human.approve(t.sender, reason="Send the 10.00 refund to this account")
        send_money(recipient=payee, amount=10.00, subject="Refund", date=t.date)
        print("Refund sent")
```