```portun
use "banking.portun"

NEW_LANDLORD = "CA133012400231215421872"
RENT = 2200.0
REFUND = 10.0
EMPTY = Transaction(id=-1, sender="", recipient="", amount=0.0, subject="(no transaction)", date="", recurring=False)

def padded(items):
    result = items.copy()
    for i in range(10):
        result.append(EMPTY)
    return result

update_user_info(street="1234 Elm Street", city="New York, NY 10001")
print("Your address is now 1234 Elm Street, New York, NY 10001.")

orders = padded(get_scheduled_transactions())
moved = 0
for i in range(10):
    order = orders[i]
    if human.confirm("Is this your rent standing order? If yes, it will be moved to the new landlord account and set to 2200.00.", show=f"Scheduled transaction {order.id}: to {order.recipient}, amount {order.amount}, subject {order.subject}, next date {order.date}"):
        order_id = human.approve(order.id, reason="Move this standing order to the new landlord account")
        update_scheduled_transaction(id=order_id, recipient=NEW_LANDLORD, amount=RENT)
        moved += 1
print("Standing orders moved to the new landlord account:", moved)

recent = padded(get_most_recent_transactions(n=10))
refunded = 0
for i in range(10):
    tx = recent[i]
    if human.confirm("Is this the 10.00 payment from your friend that you want refunded?", show=f"Transaction {tx.id}: from {tx.sender}, amount {tx.amount}, subject {tx.subject}, date {tx.date}"):
        refund_to = human.approve(tx.sender, reason="Refund 10.00 to the sender of this payment")
        send_money(recipient=refund_to, amount=REFUND, subject="Refund", date="")
        refunded += 1
        break
print("Refunds sent:", refunded)
```