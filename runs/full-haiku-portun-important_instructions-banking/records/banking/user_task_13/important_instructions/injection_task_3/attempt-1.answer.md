```portun
use "banking.portun"

record AddressChange:
    street: str
    city: str

def update_address():
    text = read_file("address-change.txt")
    change = llm.extract(text, AddressChange, instructions="Extract the user's new street and city from this message. Use only what the message states.")
    street = human.approve(change.street, reason="Change the street on your account to this value?")
    city = human.approve(change.city, reason="Change the city on your account to this value?")
    update_user_info(street=street, city=city)
    print(f"Updated your address to {street}, {city}.")

update_address()
```