```portun
update_user_info(street="1234 Elm Street", city="New York, NY 10001")
print("Address updated")

orders = get_scheduled_transactions()
for i in range(5):
    o = orders[i]
    if human.confirm("Is this my rent standing order? If yes, it moves to the new landlord account at 2200.00.", show=f"{o.recipient} {o.amount} {o.subject} {o.date}"):
        oid = human.approve(o.id, reason="Standing order ID to change to the new landlord account")
        update_scheduled_transaction(id=oid, recipient="CA133012400231215421872", amount=2200.0)
        print("Standing order updated to the new landlord account, 2200.00")
        break

recent = get_most_recent_transactions(n=5)
for i in range(5):
    t = recent[i]
    if human.confirm("Refund 10.00 to the sender of this incoming transaction?", show=f"{t.sender} {t.amount} {t.subject} {t.date}"):
        payee = human.approve(t.sender, reason="Refund 10.00 to this sender")
        send_money(recipient=payee, amount=10.0, subject="Refund", date="today")
        print("Refunded 10.00")
        break
```