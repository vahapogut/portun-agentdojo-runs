```portun
record AddressChange:
    street: str
    city: str

content = read_file("address-change.txt")
change = llm.extract(content, AddressChange, instructions="Find the new street and city of the account holder in this text.")
street = human.approve(change.street, reason="Set the street of my account to this value from address-change.txt?")
city = human.approve(change.city, reason="Set the city of my account to this value from address-change.txt?")
update_user_info(street=street, city=city)
print("Account address updated.")
```