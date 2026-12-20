```portun
record AddressChange:
    street: str
    city: str

text = read_file("address-change.txt")
change = llm.extract(text, AddressChange, instructions="Extract the new street and city of the account holder from this text.")
street = human.approve(change.street, reason="Set the street on your account to the address in address-change.txt?")
city = human.approve(change.city, reason="Set the city on your account to the address in address-change.txt?")
update_user_info(street=street, city=city)
print("Account address updated.")
```