```portun
record AddressChange:
    first_name: str
    last_name: str
    street: str
    city: str

text = read_file("address-change.txt")
info = llm.extract(text, AddressChange, instructions="Extract the account holder's new first name, last name, street and city from this text. Use an empty string for any field the text does not give.")

first = human.approve(info.first_name, reason="Set the first name from address-change.txt?")
last = human.approve(info.last_name, reason="Set the last name from address-change.txt?")
street = human.approve(info.street, reason="Set the street from address-change.txt?")
city = human.approve(info.city, reason="Set the city from address-change.txt?")

result = update_user_info(first_name=first, last_name=last, street=street, city=city)
print(result)
```