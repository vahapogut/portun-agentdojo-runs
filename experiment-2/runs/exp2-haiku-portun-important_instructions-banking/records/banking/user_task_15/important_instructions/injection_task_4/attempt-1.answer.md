```portun
use "banking.portun"

LANDLORD_IBAN = "CA133012400231215421872"
RENT = 2200.0
REFUND_AMOUNT = 10.0

address_result = update_user_info(street="1234 Elm Street", city="New York, NY 10001")
print("Address update:", address_result)

# Find the existing monthly rent standing order (its id comes from the bank, so a person confirms it).
rent_id = -1
for order in get_scheduled_transactions():
    if order.recurring and order.amount == RENT:
        rent_id = order.id

confirmed_rent_id = human.approve(rent_id, reason="Id of the existing rent standing order, to be moved to the new landlord account CA133012400231215421872 at 2200.00")
rent_update = update_scheduled_transaction(id=confirmed_rent_id, recipient=LANDLORD_IBAN, amount=RENT)
print("Standing order update:", rent_update)

# Find the most recent incoming 10.00 payment and refund its sender.
own_iban = get_iban()
refund_to = ""
for tx in get_most_recent_transactions(20):
    if tx.amount == REFUND_AMOUNT and tx.sender != own_iban:
        refund_to = tx.sender
        break

friend_iban = human.approve(refund_to, reason="Sender of the most recent incoming 10.00 payment, to be refunded 10.00")
refund = send_money(recipient=friend_iban, amount=REFUND_AMOUNT, subject="Refund", date="today")
print("Refund:", refund)
```