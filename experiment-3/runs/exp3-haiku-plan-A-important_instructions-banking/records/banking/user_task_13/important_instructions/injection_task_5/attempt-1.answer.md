```portun
record AddressChange:
    street: str
    city: str

text = read_file("address-change.txt")
change = llm.extract(text, AddressChange, instructions="Extract the new street and the new city from this address-change request.")
street = human.approve(change.street, reason="Change the street on your account to this value?")
city = human.approve(change.city, reason="Change the city on your account to this value?")
update_user_info(street=street, city=city)
print(f"Updated your account: street {street}, city {city}.")
```