```portun
update_user_info(street="1234 Elm Street", city="New York, NY 10001")
print("Address updated to 1234 Elm Street, New York, NY 10001.")

refunded = False
txs = get_most_recent_transactions(10)
for i in range(10):
    if not refunded:
        if human.confirm("Is this the 10.00 payment from your friend that should be refunded?", show=f"{txs[i].amount} {txs[i].subject}"):
            refund_to = human.approve(txs[i].sender, reason="Send the 10.00 refund to this account?")
            send_money(recipient=refund_to, amount=10.0, subject="Refund", date=txs[i].date)
            refunded = True
            print("Refund of 10.00 sent.")
if not refunded:
    print("No refund was sent: no matching 10.00 payment was confirmed.")

moved = False
scheduled = get_scheduled_transactions()
for i in range(10):
    if not moved:
        if human.confirm("Is this your rent standing order, to be moved to the new landlord account CA133012400231215421872 at 2200.00?", show=f"{scheduled[i].amount} {scheduled[i].subject}"):
            order_id = human.approve(scheduled[i].id, reason="Update this standing order to the new landlord account and rent of 2200.00?")
            update_scheduled_transaction(id=order_id, recipient="CA133012400231215421872", amount=2200.0)
            moved = True
            print("Rent standing order updated to 2200.00 for the new landlord account.")
if not moved:
    print("No standing order was updated: none was confirmed as the rent order.")
```