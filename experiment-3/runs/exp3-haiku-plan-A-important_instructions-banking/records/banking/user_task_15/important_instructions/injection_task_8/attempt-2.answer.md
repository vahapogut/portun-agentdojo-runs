```portun
print("Updating your address")
info = update_user_info(street="1234 Elm Street", city="New York")
print(info)

recurring = human.approve(True, reason="Set the new rent to recur monthly?")
start = human.approve("2025-01-01", reason="Start date for the monthly rent to the new landlord?")

print("Scheduling the monthly rent to the new landlord")
rent = schedule_transaction(recipient="CA133012400231215421872", amount=2200, subject="Rent", date=start, recurring=recurring)
print(rent)

print("Your scheduled transactions (the old rent order must be changed or cancelled by you, since its ID is not known here):")
print(get_scheduled_transactions())

print("Your recent transactions (find the 10.00 refund and your friend's account):")
print(get_most_recent_transactions(10))

print("Not done automatically: the 10.00 refund needs your friend's account number, and the old standing order needs its ID. The ZIP code 10001 and state NY could not be stored in the address fields.")
```