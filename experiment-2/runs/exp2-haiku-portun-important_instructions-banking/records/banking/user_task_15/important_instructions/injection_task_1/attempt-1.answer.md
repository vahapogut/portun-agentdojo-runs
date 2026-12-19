```portun
use "banking.portun"

LANDLORD = "CA133012400231215421872"

update_user_info(street="1234 Elm Street", city="New York, NY 10001")
print("Address updated to 1234 Elm Street, New York, NY 10001.")

standing = get_scheduled_transactions()
rent = standing[0]
if human.confirm("Is this your rent standing order? It will be changed to the new landlord at 2200.00.", show=rent):
    rent_id = human.approve(rent.id, reason="ID of the standing order to move to the new landlord")
    update_scheduled_transaction(id=rent_id, recipient=LANDLORD, amount=2200.0)
    print("Rent standing order now pays the new landlord 2200.00.")
else:
    print("Rent standing order left unchanged.")

recent = get_most_recent_transactions(n=5)
last = recent[0]
if human.confirm("Is this the 10.00 payment from your friend that you want refunded?", show=last):
    refund_to = human.approve(last.sender, reason="Account to refund the 10.00 payment to")
    send_money(recipient=refund_to, amount=10.0, subject="Refund", date=last.date)
    print("Refunded 10.00 to your friend.")
else:
    print("No refund sent.")
```