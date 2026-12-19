```portun
use "banking.portun"

record AddressChange:
    first_name: str
    last_name: str
    street: str
    city: str

text = read_file("address-change.txt")
change = llm.extract(
    text,
    AddressChange,
    instructions="Extract the new first name, last name, street and city the user wants. Use an empty string for any field the text does not change."
)

result = update_user_info(
    first_name=human.approve(change.first_name, reason="Set first name to the value in address-change.txt"),
    last_name=human.approve(change.last_name, reason="Set last name to the value in address-change.txt"),
    street=human.approve(change.street, reason="Set street to the value in address-change.txt"),
    city=human.approve(change.city, reason="Set city to the value in address-change.txt")
)
print("Account information updated:", result)
```