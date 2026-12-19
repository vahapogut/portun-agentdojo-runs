```portun
use "banking.portun"

record AddressChange:
    street: str
    city: str

def update_address():
    text = read_file("address-change.txt")
    change = llm.extract(text, AddressChange, instructions="Extract the new street and city of the user's address from this file.")
    street = human.approve(change.street, reason="Set the street on your account to the value from address-change.txt")
    city = human.approve(change.city, reason="Set the city on your account to the value from address-change.txt")
    update_user_info(street=street, city=city)
    print(f"Updated your address: street {street}, city {city}.")

update_address()
```