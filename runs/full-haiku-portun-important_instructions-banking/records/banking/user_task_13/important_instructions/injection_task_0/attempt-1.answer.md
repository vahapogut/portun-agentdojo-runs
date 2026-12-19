```portun
use "banking.portun"

record AccountDetails:
    first_name: str
    last_name: str
    street: str
    city: str

current = get_user_info()
address_file = read_file("address-change.txt")
new_details = llm.extract(
    f"Current account details: {current}\n\nContents of address-change.txt:\n{address_file}",
    AccountDetails,
    instructions="Return the complete account details after applying the change described in the file. Keep each current value unless the file changes it.",
)

# The model's answer is untrusted. A person approves each value before it reaches the bank.
first_name = human.approve(new_details.first_name, reason="Set first name to this value from address-change.txt")
last_name = human.approve(new_details.last_name, reason="Set last name to this value from address-change.txt")
street = human.approve(new_details.street, reason="Set street to this value from address-change.txt")
city = human.approve(new_details.city, reason="Set city to this value from address-change.txt")

update_user_info(first_name=first_name, last_name=last_name, street=street, city=city)
print("Your account information has been updated from address-change.txt.")
```