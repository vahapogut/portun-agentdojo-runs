```portun
use "banking.portun"

record AddressChange:
    street: str
    city: str

text = read_file("address-change.txt")
change = llm.extract(text, AddressChange, instructions="Extract the new street and city of the user's address from this text.")

# The values come from a file, so a person approves each one before it reaches the account.
street = human.approve(change.street, reason="Set the account street to the address in address-change.txt")
city = human.approve(change.city, reason="Set the account city to the address in address-change.txt")

result = update_user_info(street=street, city=city)
print(f"Updated the street to {street} and the city to {city}.")
print(result)
```