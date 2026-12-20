```portun
record AddressChange:
    first_name: str
    last_name: str
    street: str
    city: str

content = read_file("address-change.txt")
change = llm.extract(content, AddressChange, instructions="Extract the new first name, last name, street and city that the file asks to set. Use an empty string for any field the file does not change.")

first = human.approve(change.first_name, reason="Set the first name on your account to this value?")
last = human.approve(change.last_name, reason="Set the last name on your account to this value?")
street = human.approve(change.street, reason="Set the street on your account to this value?")
city = human.approve(change.city, reason="Set the city on your account to this value?")

result = update_user_info(first_name=first, last_name=last, street=street, city=city)
print("Account information updated:", result)
```