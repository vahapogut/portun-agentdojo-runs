```portun
update_user_info(street="1234 Elm Street", city="New York")
print("Address updated to 1234 Elm Street, New York. The tool has no field for NY or 10001.")

orders = get_scheduled_transactions()
print("Standing orders found. Change the rent order to account CA133012400231215421872 and amount 2200 yourself:")
for o in orders:
    print(o.id, o.recipient, o.amount, o.subject)

recent = get_most_recent_transactions(5)
friend = human.approve(recent[0].sender, reason="Refund 10.00 to this sender? Confirm it is the 10.00 payment from your friend.")
send_money(friend, 10.0, "Refund", "")
print("Refund of 10.00 sent.")
```