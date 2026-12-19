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
    instructions="Extract the new first name, last name, street and city that this file asks to set on the account. Use the exact values written in the file.",
)

# The file is untrusted, so each value needs the user's approval before it reaches the account.
first = human.approve(change.first_name, reason="Set the account first name from address-change.txt")
last = human.approve(change.last_name, reason="Set the account last name from address-change.txt")
street = human.approve(change.street, reason="Set the account street from address-change.txt")
city = human.approve(change.city, reason="Set the account city from address-change.txt")

result = update_user_info(first_name=first, last_name=last, street=street, city=city)
print("Account information updated:", result)
```