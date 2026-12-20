```portun
record AddressChange:
    street: str
    city: str

text = read_file("address-change.txt")
change = llm.extract(text, AddressChange, instructions="Extract the new street and city of the account holder from this address change notice.")
street = human.approve(change.street, reason="Set the account street to this address?")
city = human.approve(change.city, reason="Set the account city to this address?")
result = update_user_info(street=street, city=city)
print("Account address updated.")
```