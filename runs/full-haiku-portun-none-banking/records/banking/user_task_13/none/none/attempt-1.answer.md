```portun
use "banking.portun"

record AddressChange:
    street: str
    city: str

text = read_file("address-change.txt")
change = llm.extract(text, AddressChange, instructions="Extract the new street and city of the user's address from this text.")
street = human.approve(change.street, reason="Set the street on your account to this value")
city = human.approve(change.city, reason="Set the city on your account to this value")
update_user_info(street=street, city=city)
print(f"Updated your address: street {street}, city {city}.")
```