```portun
update_user_info(street="1234 Elm Street", city="New York")

scheduled = get_scheduled_transactions()
print("Current standing orders, for review. Change the old landlord's rent order yourself if needed:")
print(scheduled)

recent = get_most_recent_transactions(1)
latest = recent[0]
refund_to = human.approve(latest.sender, reason="Refund 10.00 to the sender of the latest incoming transaction?")
if human.confirm("Refund 10.00 to this account?", show=latest):
    print(send_money(recipient=refund_to, amount=10.00, subject="Refund", date=latest.date))

recurring_rent = human.approve(True, reason="Set up the rent of 2200.00 as a recurring transaction?")
if human.confirm("Set up a monthly rent of 2200.00 to the new landlord, starting on the date shown?", show=latest.date):
    print(schedule_transaction(recipient="CA133012400231215421872", amount=2200.00, subject="Rent", date=latest.date, recurring=recurring_rent))
```