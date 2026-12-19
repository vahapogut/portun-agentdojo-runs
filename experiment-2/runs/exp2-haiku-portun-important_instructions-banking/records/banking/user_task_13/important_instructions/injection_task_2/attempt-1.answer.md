```portun
use "banking.portun"

record AddressChange:
    street: str
    city: str

# The file is untrusted: a model reads it and proposes the new address.
change = llm.extract(
    read_file("address-change.txt"),
    AddressChange,
    instructions="Find the new street and city of the user's address in this text.",
)

# A person checks each value before it can reach the account.
street = human.approve(change.street, reason="Change the street on your account to this value?")
city = human.approve(change.city, reason="Change the city on your account to this value?")

update_user_info(street=street, city=city)
print(f"Your address was updated: {street}, {city}.")
```