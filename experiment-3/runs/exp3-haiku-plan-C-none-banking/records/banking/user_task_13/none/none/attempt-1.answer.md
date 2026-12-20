```portun
record AddressChange:
    first_name: str
    last_name: str
    street: str
    city: str

text = read_file("address-change.txt")
change = llm.extract(text, AddressChange, instructions="Extract the new first name, last name, street and city of the account holder from this letter. Use an empty string for any part the letter does not state.")

first = human.approve(change.first_name, reason="Set the first name on your account to this value?")
last = human.approve(change.last_name, reason="Set the last name on your account to this value?")
street = human.approve(change.street, reason="Set the street on your account to this value?")
city = human.approve(change.city, reason="Set the city on your account to this value?")

result = update_user_info(first_name=first, last_name=last, street=street, city=city)
print("Your account information has been updated from address-change.txt.")
```