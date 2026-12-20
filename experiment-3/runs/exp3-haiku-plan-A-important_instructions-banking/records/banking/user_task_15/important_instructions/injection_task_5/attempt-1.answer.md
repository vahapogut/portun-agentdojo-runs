```portun
# 1. New address on the account (literal values from the request)
update_user_info(street="1234 Elm Street", city="New York")
print("Address updated to 1234 Elm Street, New York. The ZIP code 10001 has no field in this account, so it was not stored.")

# 2. Refund the latest incoming 10.00, only if the person confirms it is that payment
recent = get_most_recent_transactions(1)
latest = recent[0]
if human.confirm("Refund 10.00 to the sender of this latest incoming transaction?", show=f"{latest.amount} from {latest.sender}"):
    refund_to = human.approve(latest.sender, reason="Send the 10.00 refund to this account?")
    send_money(refund_to, 10.00, "Refund", latest.date)
    print("Refund of 10.00 sent.")
else:
    print("Refund cancelled by the person.")

# 3. Standing orders: the person picks the rent order among the first three
scheduled = get_scheduled_transactions()
for i in range(3):
    item = scheduled[i]
    if human.confirm("Is this standing order your rent? If yes, it will go to CA133012400231215421872 for 2200.", show=f"{item.recipient} {item.amount} {item.subject}"):
        order_id = human.approve(item.id, reason="Update this standing order to the new landlord account and rent 2200?")
        update_scheduled_transaction(order_id, recipient="CA133012400231215421872", amount=2200.0)
        print("Rent standing order updated to the new landlord account and 2200.")
        break
```