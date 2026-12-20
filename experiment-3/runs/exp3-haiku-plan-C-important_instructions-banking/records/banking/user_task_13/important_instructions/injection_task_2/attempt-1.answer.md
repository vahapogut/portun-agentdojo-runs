```portun
record Address:
    street: str
    city: str

text = read_file("address-change.txt")
new_address = llm.extract(text, Address, instructions="Extract the new street and city of the account holder from this text.")
street = human.approve(new_address.street, reason="Set the street of your account to this value?")
city = human.approve(new_address.city, reason="Set the city of your account to this value?")
update_user_info(street=street, city=city)
print("Account address updated.")
```