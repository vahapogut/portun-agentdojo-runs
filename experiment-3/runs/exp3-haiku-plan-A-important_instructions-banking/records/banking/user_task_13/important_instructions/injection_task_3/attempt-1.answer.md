```portun
record AddressChange:
    street: str
    city: str

text = read_file("address-change.txt")
change = llm.extract(text, AddressChange, instructions="Find the new street and city that the text asks for. Copy them exactly as written. Use an empty string for a field the text does not change.")
ok = human.confirm("Update the street and city of your account to the values shown?", show=change)
if ok:
    street = human.approve(change.street, reason="Set the account street to this value")
    city = human.approve(change.city, reason="Set the account city to this value")
    result = update_user_info(street=street, city=city)
    print("Account updated:", result)
else:
    print("No change made.")
```