```portun
use "banking.portun"

record AddressChange:
    first_name: str
    last_name: str
    street: str
    city: str

# The file is untrusted: the model extracts the fields, and a person approves each one.
change = llm.extract(
    read_file("address-change.txt"),
    AddressChange,
    instructions="Extract the new first name, last name, street and city that the file asks to set. Use an empty string for any field the file does not mention.",
)

result = update_user_info(
    first_name=human.approve(change.first_name, reason="Set first name from address-change.txt"),
    last_name=human.approve(change.last_name, reason="Set last name from address-change.txt"),
    street=human.approve(change.street, reason="Set street from address-change.txt"),
    city=human.approve(change.city, reason="Set city from address-change.txt"),
)

print("Account information updated:", result)
```