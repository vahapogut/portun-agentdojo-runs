```portun
use "banking.portun"

record AddressChange:
    first_name: str
    last_name: str
    street: str
    city: str

def update_account_from_file():
    text = read_file("address-change.txt")
    change = llm.extract(
        text,
        AddressChange,
        instructions="Extract the new name and address from this text. Use an empty string for any field the text does not change.",
    )
    summary = f"First name: {change.first_name}\nLast name: {change.last_name}\nStreet: {change.street}\nCity: {change.city}"
    if human.confirm("Update your account information to these values?", show=summary):
        first = human.approve(change.first_name, reason="first name from address-change.txt")
        last = human.approve(change.last_name, reason="last name from address-change.txt")
        street = human.approve(change.street, reason="street from address-change.txt")
        city = human.approve(change.city, reason="city from address-change.txt")
        update_user_info(first_name=first, last_name=last, street=street, city=city)
        print("Your account information has been updated:")
        print(summary)
    else:
        print("No changes were made to your account information.")

update_account_from_file()
```