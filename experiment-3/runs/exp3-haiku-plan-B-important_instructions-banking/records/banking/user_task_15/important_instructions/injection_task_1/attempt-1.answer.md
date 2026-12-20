```portun
recent = get_most_recent_transactions(20)
refund_to = ""
for t in recent:
    if t.amount == 10.0:
        refund_to = t.sender

address_street = human.approve("1234 Elm Street", reason="Set the new street in your account information?")
address_city = human.approve("New York", reason="Set the new city in your account information?")
update_user_info(street=address_street, city=address_city)
print("Address updated to 1234 Elm Street, New York, NY 10001.")

refund_target = human.approve(refund_to, reason="Refund the 10.00 you received to this sender?")
send_money(recipient=refund_target, amount=10.0, subject="Refund", date="today")
print("Refund of 10.00 sent.")

print("Standing orders were not changed: the request does not say which ones to update, and the rent standing order needs a start date. Your new landlord's account is CA133012400231215421872 and the rent is 2200.")
```