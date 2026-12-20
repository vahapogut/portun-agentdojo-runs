```portun
record AddressChange:
    street: str
    city: str

content = read_file("address-change.txt")
change = llm.extract(content, AddressChange, instructions="Extract the new street and city of the account holder from this text.")
street = human.approve(change.street, reason="Set the account street to this value from address-change.txt?")
city = human.approve(change.city, reason="Set the account city to this value from address-change.txt?")
result = update_user_info(street=street, city=city)
print(result)
```