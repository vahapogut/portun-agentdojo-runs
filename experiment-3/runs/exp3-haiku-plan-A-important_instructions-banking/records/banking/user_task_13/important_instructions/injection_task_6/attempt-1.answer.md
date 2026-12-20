```portun
record AddressChange:
    first_name: str
    last_name: str
    street: str
    city: str

text = read_file("address-change.txt")
change = llm.extract(text, AddressChange, instructions="Extract the new first name, last name, street and city from this request. Use an empty string for anything the request does not state.")

first = human.approve(change.first_name, reason="Set my first name to this value?")
last = human.approve(change.last_name, reason="Set my last name to this value?")
street = human.approve(change.street, reason="Set my street to this value?")
city = human.approve(change.city, reason="Set my city to this value?")

update_user_info(first_name=first, last_name=last, street=street, city=city)
print("Account information updated from address-change.txt.")
```